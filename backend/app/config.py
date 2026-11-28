from dotenv import load_dotenv
load_dotenv()
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'pricepulse.db'}")
SECRET_KEY = os.getenv("SECRET_KEY", "development-only-change-me")
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "ChangeMe123!")
DATA_DIR = Path(os.getenv("PRICEPULSE_DATA_DIR", str(BASE_DIR / "data")))
MODEL_DIR = BASE_DIR / "ml_models" / "saved_models"
AUTO_PRICING_ENABLED = os.getenv("AUTO_PRICING_ENABLED", "false").lower() == "true"
MONITOR_INTERVAL_SECONDS = int(os.getenv("MONITOR_INTERVAL_SECONDS", "60"))

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
KAFKA_TOPIC = os.getenv("KAFKA_TOPIC", "pricepulse-events")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
REALTIME_WINDOW_SECONDS = int(os.getenv("REALTIME_WINDOW_SECONDS", "300"))
FLASH_SALE_ORDER_THRESHOLD = int(os.getenv("FLASH_SALE_ORDER_THRESHOLD", "5"))
