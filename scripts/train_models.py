from pathlib import Path
import sys, json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from backend.app.ml import train_models
print(json.dumps(train_models(),indent=2))
