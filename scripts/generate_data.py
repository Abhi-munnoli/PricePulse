from pathlib import Path
import sys, random
from datetime import datetime, timedelta, timezone
import numpy as np
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend.app.database import Base, engine, SessionLocal
from backend.app.models import Product, SalesHistory, CompetitorPrice, Order, OrderItem
from backend.app.security import hash_password
from backend.app.models import User
from backend.app.config import ADMIN_USERNAME, ADMIN_PASSWORD, DATA_DIR

def main():
    random.seed(42); np.random.seed(42)
    out=DATA_DIR/"generated"; out.mkdir(parents=True,exist_ok=True)
    Base.metadata.create_all(bind=engine)
    db=SessionLocal()
    if db.query(Product).count() == 0:
        categories=["Electronics","Home","Fashion","Beauty","Sports","Books","Kitchen","Toys"]
        rows=[]
        for i in range(100):
            category=categories[i%len(categories)]
            cost=round(random.uniform(120,5000),2)
            price=round(cost*random.uniform(1.25,1.9),2)
            p=Product(sku=f"PP-{i+1:04d}",name=f"{category} Product {i+1}",category=category,description=f"Simulated {category.lower()} item",cost_price=cost,current_price=price,min_price=round(cost*1.03,2),max_price=round(price*1.5,2),stock=random.randint(15,250),reorder_threshold=15,competitor_price=round(price*random.uniform(.88,1.12),2),season=random.choice(["all","summer","winter","festival"]))
            db.add(p); rows.append(p)
        db.commit()
    products=db.query(Product).all()
    product_map={p.id:p for p in products}
    category_base={"Electronics":7.5,"Home":5.0,"Fashion":8.0,"Beauty":6.5,"Sports":4.5,"Books":3.5,"Kitchen":5.5,"Toys":6.0}
    if db.query(SalesHistory).count() == 0:
        records=[]
        start=datetime.now(timezone.utc)-timedelta(days=180)
        category_elasticity={"Electronics":1.45,"Home":0.95,"Fashion":1.35,"Beauty":1.15,"Sports":1.05,"Books":0.75,"Kitchen":0.90,"Toys":1.25}
        for p in products:
            base=category_base.get(p.category,5.0) * random.uniform(.85,1.15)
            elasticity=category_elasticity.get(p.category,1.0)
            reference_price=float(p.current_price)
            for day in range(180):
                date=start+timedelta(days=day)
                price=reference_price * (1 + .035*np.sin(day/13) + random.uniform(-.025,.025))
                festival=int(date.month in [10,11,12])
                weekend=1.12 if date.weekday() >= 5 else 1.0
                seasonal=1.22 if festival and p.season in ["festival","all"] else (1.08 if festival else 1.0)
                price_factor=(reference_price/max(price,1))**elasticity
                expected=max(.25,base*weekend*seasonal*price_factor)
                qty=max(0,int(np.random.poisson(expected)))
                records.append({"product_id":p.id,"quantity":qty,"unit_price":round(price,2),"competitor_price":round(p.competitor_price*random.uniform(.97,1.03),2),"day_of_week":date.weekday(),"month":date.month,"festival":festival,"customer_segment":random.choice(["regular","premium","new"]),"sold_at":date+timedelta(minutes=random.randint(0,1439))})
        db.bulk_insert_mappings(SalesHistory,records); db.commit()
    if db.query(Order).count() == 0:
        sales_rows=db.query(SalesHistory).order_by(SalesHistory.sold_at).all()
        grouped={}
        for sale in sales_rows:
            if sale.quantity > 0:
                grouped.setdefault(sale.sold_at.date(), []).append(sale)
        for sale_date, day_rows in grouped.items():
            order=Order(status="completed", total=0)
            for sale in day_rows:
                product=product_map[sale.product_id]
                order.items.append(OrderItem(product_id=sale.product_id, quantity=sale.quantity, unit_price=sale.unit_price, unit_cost=product.cost_price))
                order.total += sale.quantity * sale.unit_price
            db.add(order)
        db.commit()
    if db.query(CompetitorPrice).count()==0:
        db.add_all([CompetitorPrice(product_id=p.id,competitor="Market Rival",price=p.competitor_price) for p in products]); db.commit()
    if not db.query(User).filter_by(username=ADMIN_USERNAME).first():
        db.add(User(username=ADMIN_USERNAME,password_hash=hash_password(ADMIN_PASSWORD))); db.commit()
    sales=db.query(SalesHistory).all()
    df=pd.DataFrame([{"product_id":s.product_id,"category":product_map[s.product_id].category,"price":s.unit_price,"competitor_price":s.competitor_price,"stock":product_map[s.product_id].stock,"day_of_week":s.day_of_week,"month":s.month,"festival":s.festival,"recent_avg":category_base.get(product_map[s.product_id].category,5.0),"discount_pct":0.0,"quantity":s.quantity,"sold_at":s.sold_at} for s in sales])
    df.to_csv(out/"sales_training.csv",index=False)
    pd.DataFrame([{"product_id":p.id,"sku":p.sku,"name":p.name,"category":p.category,"cost_price":p.cost_price,"current_price":p.current_price,"stock":p.stock} for p in products]).to_csv(out/"products.csv",index=False)
    print(f"Generated {len(products)} products and {len(df)} sales records.")
    db.close()

if __name__=="__main__": main()
