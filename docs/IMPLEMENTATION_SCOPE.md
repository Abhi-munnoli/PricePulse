# Implementation scope and academic requirement mapping

This document distinguishes implemented local features from advanced extensions in the
project brief. Do not describe optional items as already deployed.

| Brief requirement | Current project implementation | Status |
|---|---|---|
| Product catalogue and inventory | Product CRUD API, stock updates, reorder alerts, Streamlit catalogue | Implemented |
| Order history and sales signals | Order creation, stock decrement, sales-history records and analytics | Implemented |
| Competitor pricing | Competitor observation endpoint and price-change alerts; manual/demo inputs | Partial |
| Seasonal factors | Season field and synthetic training features (month/festival) | Partial |
| Demand forecasting | Random Forest and XGBoost regression; model metrics and inference API | Implemented |
| Price elasticity | Log-log regression over available product sales observations | Implemented with data sufficiency caveat |
| Revenue/profit optimization | Candidate-price search with price bounds, stock cap and objectives | Implemented |
| Real-time inference under 1 second | Request-driven local API; Kafka event transport is asynchronous; no formal latency benchmark/SLA | Not certified |
| Price-change alerts | Competitor and inventory alert records | Implemented |
| Flash-sale detection | Kafka order events counted in Redis five-minute per-product windows; alert threshold configurable | Implemented (rule-based demo) |
| Streamlit dashboard | Multi-page navigation, KPI cards, Plotly charts and operational forms | Implemented |
| FastAPI backend | Authenticated REST API and Swagger docs | Implemented |
| SQLite persistence | SQLAlchemy relational schema and local DB file | Implemented |
| Kafka / Redis | Active in Docker Compose event pipeline; Kafka consumer updates Redis rolling windows | Implemented (local demo) |\n| Apache Flink | Optional SQL sliding-window starter; requires separate Flink runtime and connector JAR | Optional extension, not in default stack |
| Live marketplace APIs | No live provider credentials/connectors | Extension |
| AWS EC2/S3/Lambda/CloudWatch | No cloud deployment included | Extension |
| Reinforcement learning / TensorFlow / LLM pricing | Not part of the active runtime | Extension |

## Suggested 4–5 week delivery plan

### Weeks 1–2 — Core and baseline
- Validate data quality and establish a time-aware train/test split.
- Build the product, order, inventory, and sales workflows.
- Train Random Forest baseline and record MAE/RMSE/R².
- Establish price floors, ceilings, inventory caps, and approval controls.

### Week 3 — Intermediate pricing intelligence
- Compare Random Forest with XGBoost.
- Add competitor observations and price-change alerts.
- Review demand forecasts and candidate-price simulations.
- Evaluate recommendations against a holdout period and baseline policy.

### Weeks 4–5 — Advanced extensions
- Add event ingestion and a message broker (Kafka) with an idempotent consumer.
- Add Redis for short-lived feature/cache storage only after consistency rules are defined.
- Implement stream windows and CEP for order-spike/flash-sale detection.
- Add a monitored cloud deployment and benchmark latency under load.
- Consider reinforcement learning only in an offline simulator with policy constraints.

## Evaluation guidance

The brief's 10–20% revenue uplift and 15% stockout reduction are target outcomes, not
results established by this synthetic demo. To claim uplift, run a controlled backtest or
A/B experiment against a documented baseline. Report confidence intervals, guardrail
violations, stockout rate, gross margin, and customer-facing price-change frequency.
