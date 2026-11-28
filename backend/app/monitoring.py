from datetime import datetime, timezone, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import func
from .models import SalesHistory, Product, Alert

def detect_flash_sales(db: Session, threshold_multiplier: float = 2.5):
    now=datetime.now(timezone.utc)
    recent_start=now-timedelta(minutes=5)
    baseline_start=now-timedelta(days=7)
    products=db.query(Product).filter(Product.active==True).all()
    alerts=[]
    for p in products:
        recent=float(db.query(func.coalesce(func.sum(SalesHistory.quantity),0)).filter(SalesHistory.product_id==p.id,SalesHistory.sold_at>=recent_start).scalar() or 0)
        baseline_total=float(db.query(func.coalesce(func.sum(SalesHistory.quantity),0)).filter(SalesHistory.product_id==p.id,SalesHistory.sold_at>=baseline_start,SalesHistory.sold_at<recent_start).scalar() or 0)
        baseline=(baseline_total / (7*24*12)) if baseline_total else 0
        if recent >= 3 and recent > max(1, baseline*threshold_multiplier):
            msg=f"Demand spike: {recent:.0f} units in 5 minutes versus baseline {baseline:.2f}."
            db.add(Alert(product_id=p.id,alert_type="flash_sale",severity="warning",message=msg))
            alerts.append({"product_id":p.id,"product":p.name,"recent_units":recent,"baseline_per_5min":baseline,"message":msg})
    db.commit()
    return alerts
