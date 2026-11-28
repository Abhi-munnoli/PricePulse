# Architecture

```text
Administrator
    |
    v
Streamlit UI (frontend/app.py)
    |
    | HTTP + Bearer token
    v
FastAPI (backend/app/main.py)
    |          |             |
    v          v             v
Services    ML/Forecast   Pricing/Monitoring
    |          |             |
    +----------+-------------+
               |
               v
       SQLAlchemy ORM
               |
               v
         SQLite Database
```

The ML pipeline trains Random Forest and XGBoost regressors on chronological sales data. The optimizer evaluates candidate prices, predicts demand at each candidate, caps units by available inventory, calculates revenue/profit, and selects the candidate matching the chosen objective under price constraints.
