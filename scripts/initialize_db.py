from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from backend.app.database import Base,engine
from backend.app.main import bootstrap
Base.metadata.create_all(bind=engine)
bootstrap()
print("PricePulse database initialized.")
