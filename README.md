# PricePulse — Adaptive Dynamic Pricing & Revenue Optimization Engine

A local, end-to-end academic implementation for retail/e-commerce price intelligence.
It combines a FastAPI service, Streamlit analytics workspace, SQLite persistence,
Random Forest/XGBoost demand models, constrained price optimization, and operational
monitoring endpoints.

## Quick start (Windows 10/11)

1. Extract this ZIP into a writable folder (for example `A:\\PricePulse`).
2. Install Python 3.11 or 3.12 (64-bit) and ensure the Python launcher `py` is available.
3. Double-click `setup_windows.bat` and wait for dependency installation and model setup.
4. Double-click `run_windows.bat`.
5. Open the Streamlit dashboard at http://localhost:8501.
6. API documentation is at http://127.0.0.1:8000/docs.

Default local demo login (change it in `.env` before sharing/deployment):
- Username: `admin`
- Password: `ChangeMe123!`

If the dashboard says it cannot connect, confirm the API terminal is running at
`http://127.0.0.1:8000/health`.

## Manual start (PowerShell)

From the extracted project root:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python scripts\generate_data.py
python scripts\train_models.py
```

Open two PowerShell terminals in the project root.

Terminal 1:
```powershell
.\.venv\Scripts\Activate.ps1
uvicorn backend.app.main:app --reload
```

Terminal 2:
```powershell
.\.venv\Scripts\Activate.ps1
streamlit run frontend\app.py
```


## Real-time event mode (Kafka + Redis)

For the event-driven version, install and start Docker Desktop, then run:

```powershell
docker compose up --build -d
docker compose ps
docker compose logs -f worker
```

This starts Apache Kafka, Redis, the FastAPI API, the Kafka-to-Redis worker, and Streamlit.
Open `http://localhost:8501`. The Dashboard and Flash Sale Detection pages refresh every
five seconds while **Live dashboard refresh** is enabled. Creating orders and updating
products, inventory, or competitor prices publishes events to Kafka. The worker maintains
five-minute Redis rolling order windows and creates flash-sale alerts when the configured
threshold is reached.

Stop the stack with:

```powershell
docker compose down
```

Use `run_realtime_windows.bat` as a Windows shortcut for `docker compose up --build -d`.

The original `run_windows.bat` remains available for the lightweight local mode (API +
Streamlit only); Kafka and Redis event processing require the Docker Compose stack.

See `docs/REALTIME_ARCHITECTURE.md` for the event flow, environment variables, threshold
configuration, and the optional Apache Flink SQL starter in `streaming/flink/`.

## Main workflow

1. Sign in to the workspace.
2. Add products with SKU, cost, price bounds, stock, and competitor reference price.
3. Record competitor price observations.
4. Create orders to update sales history and reduce inventory.
5. Train/retrain demand models and review MAE/RMSE/R².
6. Generate a recommendation using profit, revenue, or balanced objective.
7. Review the recommendation and explicitly approve it before a product price changes.
8. Use the what-if simulator, inventory, alerts, price history, and monitoring pages.

## Data and models

- `data/generated/sales_training.csv`: generated/synthetic training observations.
- `data/generated/products.csv`: generated product catalogue seed data.
- `pricepulse.db`: SQLite application database (products, orders, sales history, competitors,
  recommendations, price history, alerts, model metrics and user records).
- `ml_models/saved_models/`: trained scikit-learn/XGBoost model artifacts and metadata.

The training data is synthetic and intended for demonstrating the workflow. Replace it with
clean, permissioned business data before drawing commercial conclusions. The model estimates
demand, not a guaranteed optimal market price. Elasticity is an associational estimate and is
not evidence of causal price response.

## Important safeguards

- Price bounds, cost floor, inventory, and maximum price movement constrain recommendations.
- Out-of-stock products are not eligible for recommendations.
- Price changes require an explicit approval action.
- Automatic price application is disabled by default.
- Competitor observations in this build are entered through the API/UI or generated for demo;
  no live Amazon/Flipkart feed is assumed.

## Tests

```powershell
.\.venv\Scripts\Activate.ps1
pytest -q
```

## Project layout

- `backend/app/` — FastAPI routes, authentication, SQLAlchemy models, pricing, ML, monitoring.
- `frontend/app.py` — Streamlit user interface and Plotly visualizations.
- `scripts/` — synthetic data generation, model training, DB initialization, market simulation.
- `data/` — training and product CSV files.
- `ml_models/saved_models/` — trained model files.
- `tests/` — automated API/core tests.
- `docs/` — architecture, schema, and API notes.

## Scope note

This is a complete local intermediate-level project and a foundation for the 4–5 week brief.
Kafka/Flink streaming, Redis caching, cloud AWS deployment, live third-party competitor APIs,
customer clickstream ingestion, reinforcement learning, and sub-second production SLAs are
not enabled in this local build. They are documented as next-stage integrations rather than
being represented as implemented features. See `docs/IMPLEMENTATION_SCOPE.md`.
