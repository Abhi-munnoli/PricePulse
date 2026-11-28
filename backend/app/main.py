from datetime import datetime, timezone, timedelta
from fastapi import FastAPI, Depends, HTTPException, Header, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from .database import Base, engine, get_db, SessionLocal
from .models import User, Product, Order, OrderItem, SalesHistory, CompetitorPrice, Recommendation, PriceHistory, Alert, ModelMetric
from .schemas import LoginRequest, ProductCreate, OrderCreate, CompetitorUpdate, RecommendRequest, PriceDecision
from .security import hash_password, verify_password, create_token, read_token
from .config import ADMIN_USERNAME, ADMIN_PASSWORD
from .pricing import optimize_price
from .ml import train_models, predict_demand, estimate_elasticity
from .monitoring import detect_flash_sales
from .event_bus import publish_event

app = FastAPI(title="PricePulse API", version="1.0.0", description="Adaptive Dynamic Pricing & Revenue Optimization Engine")
Base.metadata.create_all(bind=engine)

def bootstrap():
    db = SessionLocal()
    try:
        if not db.query(User).filter_by(username=ADMIN_USERNAME).first():
            db.add(User(username=ADMIN_USERNAME, password_hash=hash_password(ADMIN_PASSWORD), role="admin"))
            db.commit()
    finally:
        db.close()
bootstrap()

def current_user(authorization: str | None = Header(default=None), db: Session = Depends(get_db)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Authentication required")
    username = read_token(authorization[7:])
    user = db.query(User).filter_by(username=username).first() if username else None
    if not user:
        raise HTTPException(401, "Invalid or expired token")
    return user

@app.get("/health")
def health():
    return {"status": "ok", "service": "PricePulse API"}

@app.post("/auth/login")
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter_by(username=payload.username).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(401, "Invalid username or password")
    return {"access_token": create_token(user.username), "token_type": "bearer", "username": user.username}

@app.post("/auth/logout")
def logout(user: User = Depends(current_user)):
    return {"message": "Client token cleared; discard the bearer token."}

@app.get("/products")
def products(search: str = "", category: str = "", skip: int = 0, limit: int = Query(100, le=500), db: Session = Depends(get_db), user: User = Depends(current_user)):
    q = db.query(Product).filter(Product.active == True)
    if search: q = q.filter(Product.name.ilike(f"%{search}%") | Product.sku.ilike(f"%{search}%"))
    if category: q = q.filter(Product.category == category)
    return [{"id":p.id,"sku":p.sku,"name":p.name,"category":p.category,"cost_price":p.cost_price,"current_price":p.current_price,"min_price":p.min_price,"max_price":p.max_price,"stock":p.stock,"reorder_threshold":p.reorder_threshold,"competitor_price":p.competitor_price,"season":p.season} for p in q.order_by(Product.id).offset(skip).limit(limit).all()]

@app.post("/products")
def create_product(payload: ProductCreate, db: Session = Depends(get_db), user: User = Depends(current_user)):
    if payload.min_price > payload.max_price or not payload.min_price <= payload.current_price <= payload.max_price:
        raise HTTPException(400, "Current price must be between minimum and maximum price.")
    if db.query(Product).filter_by(sku=payload.sku).first(): raise HTTPException(409, "SKU already exists")
    p = Product(**payload.model_dump())
    db.add(p); db.commit(); db.refresh(p)
    return {"id":p.id,"sku":p.sku,"name":p.name}

@app.get("/products/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    p = db.get(Product, product_id)
    if not p: raise HTTPException(404, "Product not found")
    return {"id":p.id,"sku":p.sku,"name":p.name,"category":p.category,"cost_price":p.cost_price,"current_price":p.current_price,"min_price":p.min_price,"max_price":p.max_price,"stock":p.stock,"competitor_price":p.competitor_price}

@app.put("/products/{product_id}")
def update_product(product_id: int, payload: ProductCreate, db: Session = Depends(get_db), user: User = Depends(current_user)):
    p = db.get(Product, product_id)
    if not p: raise HTTPException(404, "Product not found")
    for k,v in payload.model_dump().items(): setattr(p,k,v)
    db.commit()
    publish_event("product.updated", {"product_id": p.id, "sku": p.sku, "name": p.name, "current_price": p.current_price, "stock": p.stock})
    return {"message":"Product updated","id":p.id}

@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    p = db.get(Product, product_id)
    if not p: raise HTTPException(404, "Product not found")
    p.active = False; db.commit()
    publish_event("product.deactivated", {"product_id": p.id, "sku": p.sku})
    return {"message":"Product deactivated"}

@app.post("/orders")
def create_order(payload: OrderCreate, db: Session = Depends(get_db), user: User = Depends(current_user)):
    if not payload.items: raise HTTPException(400, "Order requires at least one item")
    order = Order(status="completed", total=0)
    db.add(order)
    try:
        db.flush()
        total = 0.0
        for line in payload.items:
            p = db.get(Product, line.product_id)
            if not p or not p.active: raise HTTPException(404, f"Product {line.product_id} not found")
            if p.stock < line.quantity: raise HTTPException(409, f"Insufficient stock for {p.name}")
            p.stock -= line.quantity
            total += p.current_price * line.quantity
            order.items.append(OrderItem(product_id=p.id, quantity=line.quantity, unit_price=p.current_price, unit_cost=p.cost_price))
            now = datetime.now(timezone.utc)
            db.add(SalesHistory(product_id=p.id, quantity=line.quantity, unit_price=p.current_price, competitor_price=p.competitor_price, day_of_week=now.weekday(), month=now.month, festival=0, customer_segment="regular", sold_at=now))
        order.total = total
        db.commit()
        for line in payload.items:
            publish_event("order.created", {"order_id": order.id, "product_id": line.product_id, "quantity": line.quantity, "total": total})
    except Exception:
        db.rollback()
        raise
    return {"order_id":order.id,"total":round(total,2),"status":order.status}

@app.get("/orders")
def orders(db: Session = Depends(get_db), user: User = Depends(current_user)):
    return [{"id":o.id,"status":o.status,"total":o.total,"created_at":o.created_at.isoformat()} for o in db.query(Order).order_by(Order.id.desc()).limit(200).all()]

@app.get("/inventory")
def inventory(db: Session = Depends(get_db), user: User = Depends(current_user)):
    return [{"product_id":p.id,"name":p.name,"stock":p.stock,"threshold":p.reorder_threshold,"status":"low" if p.stock <= p.reorder_threshold else "normal"} for p in db.query(Product).filter(Product.active==True).all()]

@app.put("/inventory/{product_id}")
def update_inventory(product_id: int, quantity: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    p=db.get(Product,product_id)
    if not p: raise HTTPException(404,"Product not found")
    if quantity < 0: raise HTTPException(400,"Inventory cannot be negative")
    p.stock=quantity; db.commit()
    publish_event("inventory.updated", {"product_id": p.id, "stock": p.stock})
    if quantity <= p.reorder_threshold:
        db.add(Alert(product_id=p.id,alert_type="low_inventory",severity="warning",message=f"{p.name} stock is {quantity}")); db.commit()
    return {"product_id":p.id,"stock":p.stock}

@app.post("/competitors/prices")
def competitor_update(payload: CompetitorUpdate, db: Session = Depends(get_db), user: User = Depends(current_user)):
    p=db.get(Product,payload.product_id)
    if not p: raise HTTPException(404,"Product not found")
    old=p.competitor_price; p.competitor_price=payload.price
    db.add(CompetitorPrice(product_id=p.id,competitor=payload.competitor,price=payload.price))
    if old and abs(old-payload.price)/old > .05:
        db.add(Alert(product_id=p.id,alert_type="competitor_price_change",severity="info",message=f"{payload.competitor} price changed from {old:.2f} to {payload.price:.2f}"))
    db.commit()
    publish_event("competitor.price_updated", {"product_id": p.id, "competitor": payload.competitor, "previous_price": old, "price": payload.price})
    return {"message":"Competitor price recorded","previous":old,"current":payload.price}

@app.get("/competitors")
def competitors(db: Session = Depends(get_db), user: User = Depends(current_user)):
    return [{"id":c.id,"product_id":c.product_id,"competitor":c.competitor,"price":c.price,"observed_at":c.observed_at.isoformat()} for c in db.query(CompetitorPrice).order_by(CompetitorPrice.observed_at.desc()).limit(500).all()]

@app.post("/pricing/recommend")
def recommend(payload: RecommendRequest, db: Session = Depends(get_db), user: User = Depends(current_user)):
    p=db.get(Product,payload.product_id)
    if not p: raise HTTPException(404,"Product not found")
    try: result=optimize_price(p,payload.objective,payload.max_change_pct)
    except ValueError as e: raise HTTPException(400,str(e))
    rec=Recommendation(product_id=p.id,current_price=p.current_price,recommended_price=result["recommended_price"],predicted_demand=result["predicted_demand"],expected_revenue=result["expected_revenue"],expected_profit=result["expected_profit"],objective=payload.objective,explanation=result["explanation"])
    db.add(rec); db.commit(); db.refresh(rec)
    result["recommendation_id"]=rec.id
    return result

@app.post("/pricing/simulate")
def simulate(payload: RecommendRequest, hypothetical_price: float = Query(gt=0), db: Session = Depends(get_db), user: User = Depends(current_user)):
    p=db.get(Product,payload.product_id)
    if not p: raise HTTPException(404,"Product not found")
    from .ml import predict_demand
    features={"category":p.category,"price":hypothetical_price,"competitor_price":p.competitor_price,"stock":p.stock,"day_of_week":datetime.now().weekday(),"month":datetime.now().month,"festival":0,"recent_avg":5.0,"discount_pct":0}
    try: demand=predict_demand(features)["demand"]; source="machine_learning"
    except Exception: demand=max(0,5*(max(p.cost_price,1)/hypothetical_price)**1.2); source="rule_based_fallback"
    units=min(p.stock,demand)
    return {"price":hypothetical_price,"demand":demand,"units":units,"revenue":hypothetical_price*units,"profit":(hypothetical_price-p.cost_price)*units,"source":source,"note":"Simulation only; actual product price is unchanged."}

@app.get("/pricing/recommendations")
def list_recommendations(status: str = "pending", db: Session = Depends(get_db), user: User = Depends(current_user)):
    q=db.query(Recommendation)
    if status: q=q.filter(Recommendation.status==status)
    return [{"id":r.id,"product_id":r.product_id,"current_price":r.current_price,"recommended_price":r.recommended_price,"predicted_demand":r.predicted_demand,"expected_revenue":r.expected_revenue,"expected_profit":r.expected_profit,"objective":r.objective,"explanation":r.explanation,"status":r.status,"created_at":r.created_at.isoformat()} for r in q.order_by(Recommendation.id.desc()).limit(300).all()]

@app.post("/pricing/approve")
def approve(payload: PriceDecision, db: Session = Depends(get_db), user: User = Depends(current_user)):
    rec=db.get(Recommendation,payload.recommendation_id)
    if not rec: raise HTTPException(404,"Recommendation not found")
    if rec.status != "pending": raise HTTPException(409,"Recommendation already processed")
    if payload.decision not in ("approve","reject"): raise HTTPException(400,"Decision must be approve or reject")
    p=db.get(Product,rec.product_id)
    if payload.decision=="approve":
        new=rec.recommended_price
        if new < max(p.min_price,p.cost_price) or new > p.max_price: raise HTTPException(400,"Recommendation violates current product price limits")
        previous=p.current_price; p.current_price=new
        db.add(PriceHistory(product_id=p.id,previous_price=previous,new_price=new,reason=rec.explanation,actor=user.username))
        rec.status="approved"
    else: rec.status="rejected"
    db.commit()
    if payload.decision == "approve":
        publish_event("price.approved", {"product_id": p.id, "previous_price": previous, "new_price": new})
    return {"recommendation_id":rec.id,"status":rec.status}

@app.get("/pricing/history")
def pricing_history(db: Session = Depends(get_db), user: User = Depends(current_user)):
    return [{"id":h.id,"product_id":h.product_id,"previous_price":h.previous_price,"new_price":h.new_price,"reason":h.reason,"actor":h.actor,"created_at":h.created_at.isoformat()} for h in db.query(PriceHistory).order_by(PriceHistory.id.desc()).limit(500).all()]

@app.post("/ml/train")
def train(db: Session = Depends(get_db), user: User = Depends(current_user)):
    try:
        result=train_models()
        for name, values in result["metrics"].items():
            db.add(ModelMetric(model_name=name, mae=values["mae"], rmse=values["rmse"], r2=values["r2"], train_size=values["train_size"], test_size=values["test_size"]))
        db.commit()
        return result
    except Exception as e:
        db.rollback()
        raise HTTPException(400,str(e))

@app.get("/ml/elasticity/{product_id}")
def product_elasticity(product_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    p=db.get(Product,product_id)
    if not p: raise HTTPException(404,"Product not found")
    rows=db.query(SalesHistory.unit_price,SalesHistory.quantity).filter(SalesHistory.product_id==product_id,SalesHistory.quantity>0).all()
    return {"product_id":product_id,"product_name":p.name,**estimate_elasticity([{"price":r.unit_price,"quantity":r.quantity} for r in rows])}

@app.get("/ml/metrics")
def metrics(db: Session = Depends(get_db), user: User = Depends(current_user)):
    from pathlib import Path
    import json
    from .config import MODEL_DIR
    path=MODEL_DIR/"metadata.json"
    if not path.exists(): return {"trained":False,"metrics":{}}
    return {"trained":True,**json.loads(path.read_text())}

@app.post("/ml/predict")
def predict(payload: dict, user: User = Depends(current_user)):
    try: return predict_demand(payload)
    except Exception as e: raise HTTPException(400,str(e))

@app.get("/alerts")
def alerts(unread_only: bool = False, db: Session = Depends(get_db), user: User = Depends(current_user)):
    q=db.query(Alert)
    if unread_only: q=q.filter(Alert.is_read==False)
    return [{"id":a.id,"product_id":a.product_id,"type":a.alert_type,"severity":a.severity,"message":a.message,"is_read":a.is_read,"created_at":a.created_at.isoformat()} for a in q.order_by(Alert.id.desc()).limit(300).all()]

@app.post("/alerts/{alert_id}/read")
def mark_alert(alert_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    a=db.get(Alert,alert_id)
    if not a: raise HTTPException(404,"Alert not found")
    a.is_read=True; db.commit()
    return {"message":"Alert marked as read"}

@app.post("/monitoring/flash-sales")
def flash_sales(db: Session = Depends(get_db), user: User = Depends(current_user)):
    results=detect_flash_sales(db)
    return {"detected":len(results),"alerts":results}

@app.get("/monitoring/status")
def monitoring_status():
    return {"status":"available","mode":"Kafka event stream + Redis rolling windows when services are running","automatic_pricing":False}

@app.get("/realtime/status")
def realtime_status(user: User = Depends(current_user)):
    import os, json
    result = {"kafka_configured": bool(os.getenv("KAFKA_BOOTSTRAP_SERVERS")), "redis_connected": False,
              "events_processed": 0, "flash_alerts": 0, "last_event": None, "recent_events": [],
              "window_seconds": int(os.getenv("REALTIME_WINDOW_SECONDS", "300")),
              "flash_sale_order_threshold": int(os.getenv("FLASH_SALE_ORDER_THRESHOLD", "5"))}
    try:
        import redis
        client = redis.Redis.from_url(os.getenv("REDIS_URL", "redis://localhost:6379/0"), decode_responses=True, socket_connect_timeout=1)
        client.ping()
        result["redis_connected"] = True
        result["events_processed"] = int(client.get("pricepulse:events:processed") or 0)
        result["flash_alerts"] = int(client.get("pricepulse:events:flash_alerts") or 0)
        raw = client.get("pricepulse:events:last")
        result["last_event"] = json.loads(raw) if raw else None
        result["recent_events"] = [json.loads(x) for x in client.lrange("pricepulse:events:recent", 0, 9)]
    except Exception as exc:
        result["redis_error"] = str(exc)
    return result

@app.get("/dashboard/summary")
def dashboard_summary(db: Session = Depends(get_db), user: User = Depends(current_user)):
    products_count=db.query(Product).filter(Product.active==True).count()
    orders_count=db.query(Order).count()
    revenue=float(db.query(func.coalesce(func.sum(Order.total),0)).scalar() or 0)
    profit=float(db.query(func.coalesce(func.sum((OrderItem.unit_price-OrderItem.unit_cost)*OrderItem.quantity),0)).scalar() or 0)
    low=db.query(Product).filter(Product.active==True,Product.stock<=Product.reorder_threshold).count()
    pending=db.query(Recommendation).filter(Recommendation.status=="pending").count()
    avg=float(db.query(func.coalesce(func.avg(Product.current_price),0)).scalar() or 0)
    return {"total_products":products_count,"total_orders":orders_count,"total_revenue":round(revenue,2),"gross_profit":round(profit,2),"average_price":round(avg,2),"low_stock_products":low,"pending_recommendations":pending}

@app.get("/dashboard/revenue")
def dashboard_revenue(db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows=db.query(Order.created_at,Order.total).order_by(Order.created_at).all()
    return [{"date":r.created_at.date().isoformat(),"revenue":r.total} for r in rows]

@app.get("/dashboard/inventory")
def dashboard_inventory(db: Session = Depends(get_db), user: User = Depends(current_user)):
    return [{"category":p.category,"stock":p.stock} for p in db.query(Product).filter(Product.active==True).all()]

@app.get("/sales/analytics")
def sales_analytics(db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows=db.query(Product.category,func.sum(OrderItem.quantity),func.sum(OrderItem.quantity*OrderItem.unit_price)).join(OrderItem,OrderItem.product_id==Product.id).group_by(Product.category).all()
    return [{"category":r[0],"units":int(r[1] or 0),"revenue":float(r[2] or 0)} for r in rows]
