# ⚡ PricePulse
### Adaptive Dynamic Pricing & Revenue Optimization Engine

<p align="center">
  **An AI-powered pricing intelligence platform for smarter retail and e-commerce decisions.**
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/Machine_Learning-RF%20%7C%20XGBoost-orange?style=for-the-badge" alt="Machine Learning">
</p>

---

## 📌 Overview

**PricePulse** is an adaptive dynamic pricing and revenue optimization platform designed to help online retail marketplaces make intelligent, data-driven pricing decisions.

Traditional retail platforms often rely on static pricing strategies, which can result in missed revenue opportunities, poor inventory utilization, and reduced competitiveness.

PricePulse addresses these challenges by combining machine learning-based demand forecasting, price elasticity estimation, competitor price intelligence, and mathematical price optimization.

The platform provides a centralized workspace where users can manage products, monitor inventory, analyze market prices, generate pricing recommendations, and approve price changes.

## 🎯 Key Features

| Feature | Description |
|---|---|
| 📊 Analytics Dashboard | Monitor revenue, orders, products, pricing performance, and alerts. |
| 📦 Product Management | Add, update, search, and manage product information. |
| 🛒 Order Management | Record customer orders and track sales activity. |
| 🏬 Inventory Intelligence | Monitor stock levels and inventory availability. |
| 🤖 Demand Forecasting | Estimate product demand using Random Forest and XGBoost models. |
| 📉 Price Elasticity | Estimate how demand is associated with changes in product prices. |
| 💡 AI Pricing Recommendations | Generate pricing suggestions based on selected business objectives. |
| ⚖️ Price Optimization | Apply pricing constraints such as cost floor, price bounds, and inventory. |
| 🔍 Competitor Intelligence | Record and analyze competitor price observations. |
| 🧪 What-If Simulator | Explore potential pricing scenarios before applying changes. |
| 🚨 Flash Sale Detection | Identify unusual order activity using rolling event windows. |
| ✅ Approval Center | Review and approve pricing recommendations before application. |
| 📜 Price History | Maintain a record of approved product price changes. |
| 📡 Real-Time Monitoring | Monitor event-processing status and operational alerts. |

## 🏗️ System Architecture

```text
                 ┌─────────────────────────┐
                 │       User Interface    │
                 │    Streamlit Dashboard  │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │       FastAPI Backend   │
                 │ Authentication & APIs   │
                 └────────────┬────────────┘
                              │
             ┌────────────────┼────────────────┐
             ▼                ▼                ▼
      ┌─────────────┐  ┌──────────────┐  ┌──────────────┐
      │  SQLite DB  │  │ ML Engine    │  │ Pricing      │
      │ Persistence │  │ RF / XGBoost │  │ Optimization │
      └─────────────┘  └──────────────┘  └──────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │  Monitoring & Alerts    │
                 │   Kafka + Redis Mode    │
                 └─────────────────────────┘
```

### Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | Streamlit, Plotly |
| Backend | Python, FastAPI |
| Database | SQLite, SQLAlchemy |
| Machine Learning | Scikit-learn, Random Forest, XGBoost |
| Data Processing | Pandas, NumPy |
| Event Streaming | Apache Kafka |
| Caching & Event Windows | Redis |
| Testing | Pytest |
| Deployment | Local Windows environment, Docker Compose |

## 🚀 Getting Started

### Prerequisites

Before running PricePulse, install:

- Windows 10 or Windows 11
- Python 3.11 or 3.12 (64-bit)
- Python Launcher (`py`)
- Git (optional)
- Docker Desktop (only for real-time event mode)

### 1. Download the Project

Extract the project ZIP into a writable directory.

Example:

```powershell
A:\PricePulse
```

### 2. Run the Setup Script

Double-click:

```text
setup_windows.bat
```

Wait for dependency installation and model setup to complete.

### 3. Start PricePulse

Double-click:

```text
run_windows.bat
```

### 4. Open the Application

| Service | URL |
|---|---|
| 📊 Streamlit Dashboard | http://localhost:8501 |
| ⚙️ FastAPI Backend | http://127.0.0.1:8000 |
| 📖 API Documentation | http://127.0.0.1:8000/docs |
| ❤️ Health Check | http://127.0.0.1:8000/health |

### Default Demo Login

```text
Username: admin
Password: ChangeMe123!
```

> ⚠️ Change the default credentials in the `.env` file before sharing or deploying the application.

---

## 🛠️ Manual Installation (PowerShell)

Run these commands from the project root.

**Step 1 — Create a virtual environment**

```powershell
py -3.11 -m venv .venv
```

**Step 2 — Activate the environment**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Step 3 — Install dependencies**

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Step 4 — Configure environment variables**

```powershell
Copy-Item .env.example .env
```

**Step 5 — Generate training data and train models**

```powershell
python scripts\generate_data.py
python scripts\train_models.py
```

### Run the Backend

Open Terminal 1:

```powershell
.\.venv\Scripts\Activate.ps1
uvicorn backend.app.main:app --reload
```

### Run the Frontend

Open Terminal 2:

```powershell
.\.venv\Scripts\Activate.ps1
streamlit run frontend\app.py
```

---

## ⚡ Real-Time Event Processing

PricePulse also supports an event-driven execution mode using **Apache Kafka and Redis**.

This mode enables event-based monitoring of orders, product updates, inventory changes, competitor price observations, and flash-sale activity.

### Start the Docker Services

Make sure Docker Desktop is installed and running.

```powershell
docker compose up --build -d
```

Check running containers:

```powershell
docker compose ps
```

Monitor the event-processing worker:

```powershell
docker compose logs -f worker
```

Open the dashboard:

```text
http://localhost:8501
```

### Event Processing Workflow

```text
Product / Order / Inventory Updates
                 │
                 ▼
          Apache Kafka
                 │
                 ▼
          Background Worker
                 │
                 ▼
              Redis
                 │
                 ▼
       Rolling Order Windows
                 │
                 ▼
        Flash Sale Detection
                 │
                 ▼
          Dashboard Alerts
```

**Real-time mode capabilities:**

- Kafka-based event publishing.
- Background event consumption.
- Redis-based five-minute rolling order windows.
- Flash-sale alerts based on configured thresholds.
- Dashboard refresh every five seconds when Live dashboard refresh is enabled.

Stop the Docker services:

```powershell
docker compose down
```

Alternatively, use:

```text
run_realtime_windows.bat
```

> Note: The standard `run_windows.bat` starts the lightweight local API and dashboard. Kafka and Redis event processing require Docker Compose.

---

## 🔄 How PricePulse Works

The main workflow follows these steps:

1. **Sign In** — Access the PricePulse workspace.
2. **Add Products** — Enter SKU, product cost, current price, price limits, stock, and competitor reference price.
3. **Track Competitors** — Record competitor price observations.
4. **Manage Orders** — Record orders and update sales history and inventory.
5. **Train ML Models** — Train or retrain demand models and review MAE, RMSE, and R² metrics.
6. **Generate Recommendations** — Select a profit, revenue, or balanced pricing objective.
7. **Review & Approve** — Evaluate recommendations and explicitly approve price changes.
8. **Analyze Performance** — Use the simulator, inventory, alerts, price history, and monitoring pages.

## 🧠 Machine Learning & Pricing Intelligence

PricePulse integrates machine learning and optimization techniques to support pricing decisions.

| Component | Purpose |
|---|---|
| Random Forest | Demand estimation using historical product and sales features. |
| XGBoost | Gradient-boosted demand prediction. |
| Price Elasticity | Estimates the association between price changes and demand. |
| Price Optimization | Evaluates candidate prices against business objectives and constraints. |
| Competitor Intelligence | Uses recorded competitor price observations. |
| Flash Sale Detection | Identifies unusual order activity through rolling event windows. |

### Pricing Objectives

The recommendation engine supports three objectives:

- **Profit Optimization** — Focus on improving estimated profit.
- **Revenue Optimization** — Focus on estimated revenue.
- **Balanced Optimization** — Balance revenue and profit considerations.

### Pricing Safeguards

- Cost-floor protection.
- Minimum and maximum price limits.
- Inventory-aware recommendations.
- Maximum price movement constraints.
- Out-of-stock product exclusion.
- Explicit approval before price changes.
- Automatic price application disabled by default.

## 📁 Project Structure

```text
PricePulse/
│
├── backend/
│   └── app/
│       ├── routes/
│       ├── models/
│       ├── services/
│       ├── pricing/
│       ├── ml/
│       └── monitoring/
│
├── frontend/
│   └── app.py
│
├── data/
│   └── generated/
│       ├── sales_training.csv
│       └── products.csv
│
├── ml_models/
│   └── saved_models/
│
├── scripts/
│   ├── generate_data.py
│   ├── train_models.py
│   ├── initialize_db.py
│   └── market_simulation.py
│
├── streaming/
│   └── flink/
│
├── tests/
│
├── docs/
│   ├── REALTIME_ARCHITECTURE.md
│   └── IMPLEMENTATION_SCOPE.md
│
├── requirements.txt
├── setup_windows.bat
├── run_windows.bat
├── run_realtime_windows.bat
├── docker-compose.yml
└── .env.example
```

## 📊 Data & Database

PricePulse uses SQLite for local application persistence.

| File / Directory | Description |
|---|---|
| `pricepulse.db` | Main application database. |
| `data/generated/sales_training.csv` | Synthetic sales training observations. |
| `data/generated/products.csv` | Generated product catalogue seed data. |
| `ml_models/saved_models/` | Trained model artifacts and metadata. |

The database stores application information including:

- Products and inventory.
- Orders and sales history.
- Competitor observations.
- Pricing recommendations.
- Price history.
- Alerts and model metrics.
- User records.

## 🧪 Testing

Run automated tests from the project root:

```powershell
.\.venv\Scripts\Activate.ps1
pytest -q
```

## ⚠️ Implementation Scope & Limitations

PricePulse is a local academic implementation intended to demonstrate an intermediate-level dynamic pricing workflow.

- Training observations are synthetic and intended for demonstration.
- Model demand estimates are not guaranteed optimal market prices.
- Elasticity estimates are associational and do not establish causal price response.
- Competitor observations are entered through the API/UI or generated for demonstration.
- No live Amazon or Flipkart price feed is assumed.
- Cloud AWS deployment, live third-party competitor APIs, customer clickstream ingestion, reinforcement learning, Apache Flink production processing, and sub-second production SLAs are not enabled in this local build.

For more details, see:

- `docs/REALTIME_ARCHITECTURE.md`
- `docs/IMPLEMENTATION_SCOPE.md`

## 🔮 Future Enhancements

Potential next-stage integrations include:

- Live competitor price API integrations.
- Cloud deployment on AWS.
- Customer clickstream ingestion.
- Advanced demand forecasting.
- Reinforcement learning for adaptive pricing.
- Apache Flink-based stream processing.
- Production-grade monitoring and scalability.

## 🎓 Project Information

**Project:** PricePulse — Adaptive Dynamic Pricing & Revenue Optimization Engine  
**Domain:** Artificial Intelligence, Machine Learning, E-Commerce & Data Analytics  
**Application Type:** Full-Stack Web Application  
**Purpose:** Academic and educational implementation of intelligent pricing and revenue optimization.

---

<p align="center">
  <b>⚡ PricePulse — Turning Market Data into Smarter Pricing Decisions.</b>
  <br>
  <i>Forecast smarter. Price better. Optimize revenue.</i>
</p>
