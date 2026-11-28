from pathlib import Path
import sys, random
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from backend.app.database import SessionLocal
from backend.app.models import Product, SalesHistory, Alert
from datetime import datetime, timezone
def main():
    db=SessionLocal()
    p=db.query(Product).first()
    if p:
        db.add(SalesHistory(product_id=p.id,quantity=random.randint(8,18),unit_price=p.current_price,competitor_price=p.competitor_price,day_of_week=datetime.now().weekday(),month=datetime.now().month,festival=0,customer_segment="regular",sold_at=datetime.now(timezone.utc)))
        db.add(Alert(product_id=p.id,alert_type="simulated_market_event",severity="info",message="A simulated market sales event was injected."))
        db.commit()
        print(f"Added simulated event for {p.sku}")
    db.close()
if __name__=="__main__": main()
