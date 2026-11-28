from pathlib import Path
import json, joblib, numpy as np, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.linear_model import LinearRegression
from .config import MODEL_DIR, DATA_DIR

FEATURES = ["category", "price", "competitor_price", "stock", "day_of_week", "month", "festival", "recent_avg", "discount_pct"]
CATEGORICAL = ["category"]
NUMERIC = [c for c in FEATURES if c not in CATEGORICAL]

def load_training_data():
    path = DATA_DIR / "generated" / "sales_training.csv"
    if not path.exists():
        raise FileNotFoundError("Training data missing. Run scripts/generate_data.py first.")
    return pd.read_csv(path, parse_dates=["sold_at"])

def train_models():
    df = load_training_data().sort_values("sold_at")
    if len(df) < 100:
        raise ValueError("At least 100 training rows are required.")
    X, y = df[FEATURES], df["quantity"].astype(float)
    split = max(int(len(df) * .8), 1)
    X_train, X_test, y_train, y_test = X.iloc[:split], X.iloc[split:], y.iloc[:split], y.iloc[split:]
    pre = ColumnTransformer([
        ("cat", Pipeline([("impute", SimpleImputer(strategy="most_frequent")), ("onehot", OneHotEncoder(handle_unknown="ignore"))]), CATEGORICAL),
        ("num", Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), NUMERIC)
    ])
    models = {"random_forest": RandomForestRegressor(n_estimators=120, max_depth=14, min_samples_leaf=2, random_state=42, n_jobs=-1)}
    try:
        from xgboost import XGBRegressor
        models["xgboost"] = XGBRegressor(n_estimators=160, max_depth=5, learning_rate=.06, subsample=.9, colsample_bytree=.9, objective="reg:squarederror", random_state=42, n_jobs=2)
    except Exception:
        pass
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    metrics = {}
    best = None
    for name, estimator in models.items():
        pipe = Pipeline([("preprocess", pre), ("model", estimator)])
        pipe.fit(X_train, y_train)
        pred = np.maximum(0, pipe.predict(X_test))
        mae = float(mean_absolute_error(y_test, pred))
        rmse = float(mean_squared_error(y_test, pred) ** .5)
        r2 = float(r2_score(y_test, pred)) if len(y_test) > 1 else 0.0
        joblib.dump(pipe, MODEL_DIR / f"{name}.joblib")
        metrics[name] = {"mae": mae, "rmse": rmse, "r2": r2, "train_size": len(X_train), "test_size": len(X_test)}
        if best is None or mae < metrics[best]["mae"]:
            best = name
    (MODEL_DIR / "metadata.json").write_text(json.dumps({"best_model": best, "metrics": metrics}, indent=2))
    return {"best_model": best, "metrics": metrics}

def load_model(name=None):
    meta_path = MODEL_DIR / "metadata.json"
    if not meta_path.exists():
        raise FileNotFoundError("Models not trained. Run scripts/train_models.py.")
    meta = json.loads(meta_path.read_text())
    name = name or meta["best_model"]
    return joblib.load(MODEL_DIR / f"{name}.joblib"), name

def predict_demand(features: dict, model_name=None):
    model, name = load_model(model_name)
    row = pd.DataFrame([{k: features.get(k, 0) for k in FEATURES}])
    value = max(0.0, float(model.predict(row)[0]))
    return {"demand": value, "model": name}

def estimate_elasticity(rows):
    df = pd.DataFrame(rows)
    if len(df) < 8 or (df["price"] <= 0).any() or (df["quantity"] <= 0).any():
        return {"elasticity": None, "reliable": False, "message": "Insufficient positive price/quantity observations."}
    X = np.log(df[["price"]].values)
    y = np.log(df["quantity"].values)
    model = LinearRegression().fit(X, y)
    coef = float(model.coef_[0])
    return {"elasticity": coef, "reliable": len(df) >= 20 and float(model.score(X, y)) > .05, "r2": float(model.score(X, y)), "message": "Associational estimate; not a causal effect."}
