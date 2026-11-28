⚡ PricePulse
Adaptive Dynamic Pricing & Revenue Optimization Engine
<p align="center">
  <strong>An AI-powered pricing intelligence platform for smarter retail and e-commerce decisions.</strong>
</p><p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/ML-Random_Forest_%7C_XGBoost-orange?style=for-the-badge" alt="Machine Learning">
</p><p align="center">
  <strong>Forecast Smarter • Price Better • Optimize Revenue</strong>
</p>🧭 Quick Navigation
<p align="center">
  <a href="#-overview">Overview</a> ·
  <a href="#-key-features">Features</a> ·
  <a href="#-application-screenshots">Screenshots</a> ·
  <a href="#-system-architecture">Architecture</a> ·
  <a href="#-getting-started">Installation</a> ·
  <a href="#-running-the-application">Run</a> ·
  <a href="#-machine-learning--pricing-intelligence">Machine Learning</a> ·
  <a href="#-project-structure">Project Structure</a>
</p>📌 Overview
PricePulse is an adaptive dynamic pricing and revenue optimization platform designed to help online retail marketplaces make intelligent, data-driven pricing decisions.

Traditional retail platforms often rely on static pricing strategies, which can result in missed revenue opportunities, poor inventory utilization, and reduced competitiveness.

PricePulse addresses these challenges by combining:
- Machine learning-based demand forecasting.
- Price elasticity estimation.
- Competitor price intelligence.
- Mathematical price optimization.
- Inventory-aware pricing recommendations.
- Real-time event monitoring.
The platform provides a centralized workspace where users can manage products, monitor inventory, analyze market prices, generate pricing recommendations, and approve price changes.
🎯 Key Features
Feature	Description
📊 Analytics Dashboard	Monitor revenue, orders, products, pricing performance, and alerts.
📦 Product Management	Add, update, search, and manage product information.
🛒 Order Management	Record customer orders and track sales activity.
🏬 Inventory Intelligence	Monitor stock levels and inventory availability.
🤖 Demand Forecasting	Estimate product demand using Random Forest and XGBoost models.
📉 Price Elasticity	Estimate how demand is associated with changes in product prices.
💡 AI Pricing Recommendations	Generate pricing suggestions based on selected business objectives.
⚖️ Price Optimization	Apply constraints such as cost floor, price bounds, and inventory.
🔍 Competitor Intelligence	Record and analyze competitor price observations.
🧪 What-If Simulator	Explore potential pricing scenarios before applying changes.
🚨 Flash Sale Detection	Identify unusual order activity using rolling event windows.
✅ Approval Center	Review and approve pricing recommendations before application.
📜 Price History	Maintain a record of approved product price changes.
📡 Real-Time Monitoring	Monitor event-processing status and operational alerts.


🖥️ Application Screenshots
Explore the PricePulse workspace through the screenshots below. Each screenshot is a separate PNG image file stored in docs/screenshots/, so GitHub renders them individually.
🔐 Sign-in & Overview Dashboard
<p align="center">
  <img src="docs/screenshots/01-login.png" alt="PricePulse sign-in page" width="90%">
  <br><em>PricePulse secure workspace sign-in</em>
</p><p align="center">
  <img src="docs/screenshots/02-dashboard-overview.png" alt="PricePulse business overview dashboard" width="90%">
  <br><em>Business overview with revenue, products, orders, inventory and alerts</em>
</p><p align="center">
  <img src="docs/screenshots/03-dashboard-analytics.png" alt="PricePulse dashboard analytics" width="90%">
  <br><em>Dashboard charts, sales performance and latest pricing recommendations</em>
</p>📦 Product, Order & Inventory Management
<p align="center">
  <img src="docs/screenshots/04-products-list.png" alt="Product catalogue" width="90%">
  <br><em>Product catalogue with search, category filters and stock status</em>
</p><p align="center">
  <img src="docs/screenshots/05-product-form.png" alt="Add product form" width="90%">
  <br><em>Add products with pricing, stock, reorder and competitor details</em>
</p><p align="center">
  <img src="docs/screenshots/06-orders.png" alt="Order management" width="90%">
  <br><em>Order records, order totals and order creation</em>
</p><p align="center">
  <img src="docs/screenshots/07-inventory.png" alt="Inventory management" width="90%">
  <br><em>Inventory levels, reorder thresholds and stock distribution</em>
</p>🔍 Competitor Intelligence & Demand Analytics
<p align="center">
  <img src="docs/screenshots/08-competitor-intelligence.png" alt="Competitor price intelligence" width="90%">
  <br><em>Recorded competitor price observations and comparisons</em>
</p><p align="center">
  <img src="docs/screenshots/09-demand-forecasting.png" alt="Demand forecasting" width="90%">
  <br><em>Model training metrics and demand prediction controls</em>
</p><p align="center">
  <img src="docs/screenshots/10-price-elasticity.png" alt="Price elasticity analysis" width="90%">
  <br><em>Product-level price elasticity estimate and reliability indicators</em>
</p>🤖 AI Recommendations & Price Optimization
<p align="center">
  <img src="docs/screenshots/11-ai-recommendations.png" alt="AI price recommendations" width="90%">
  <br><em>AI-assisted pricing recommendations with review and approval controls</em>
</p><p align="center">
  <img src="docs/screenshots/12-price-optimization.png" alt="Price optimization" width="90%">
  <br><em>Compare pricing objectives and review pending recommendations</em>
</p><p align="center">
  <img src="docs/screenshots/13-what-if-simulator.png" alt="What-if price simulator" width="90%">
  <br><em>Simulate hypothetical price changes without changing live catalogue prices</em>
</p>📜 Price History & Analytics
<p align="center">
  <img src="docs/screenshots/14-price-history.png" alt="Price history" width="90%">
  <br><em>Approved price changes, timestamps and recorded reasons</em>
</p><p align="center">
  <img src="docs/screenshots/15-analytics-reports.png" alt="Analytics and reports" width="90%">
  <br><em>Sales analytics, category revenue and units sold</em>
</p>Screenshot note: These screenshots show the application interface captured in the local PricePulse environment. Dashboard values shown are demonstration data and should not be interpreted as live commercial marketplace results.

🏗️ System Architecture
                   ┌──────────────────────────┐
                   │       USER INTERFACE     │
                   │    Streamlit Dashboard  │
                   └────────────┬─────────────┘
                                │
                                ▼
                   ┌──────────────────────────┐
                   │      FASTAPI BACKEND     │
                   │ Authentication & APIs   │
                   └────────────┬─────────────┘
                                │
              ┌─────────────────┼─────────────────┐
              ▼                 ▼                 ▼
       ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
       │  SQLite DB   │  │  ML ENGINE   │  │   PRICING    │
       │ Persistence  │  │ RF / XGBoost │  │ Optimization │
       └──────────────┘  └──────────────┘  └──────────────┘
                                │
                                ▼
                   ┌──────────────────────────┐
                   │   MONITORING & ALERTS    │
                   │     Kafka + Redis        │
                   └──────────────────────────┘
🧰 Technology Stack
Layer	Technologies
Frontend	Streamlit, Plotly
Backend	Python, FastAPI
Database	SQLite, SQLAlchemy
Machine Learning	Scikit-learn, Random Forest, XGBoost
Data Processing	Pandas, NumPy
Event Streaming	Apache Kafka
Caching & Event Windows	Redis
Testing	Pytest
Deployment	Local Windows environment, Docker Compose


🚀 Getting Started
📋 Prerequisites
Before running PricePulse, install:
- Windows 10 or Windows 11.
- Python 3.11 or 3.12 (64-bit).
- Python Launcher (py).
- Git (optional).
- Docker Desktop (only for real-time event mode).
1. Create the Project Environment
Create a virtual environment from the project root:
py -3.11 -m venv .venv
2. Activate the Environment
.\.venv\Scripts\Activate.ps1
3. Install Dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
4. Configure Environment Variables
Copy-Item .env.example .env
5. Generate Training Data and Train Models
python scripts\generate_data.py
python scripts\train_models.py
▶️ Running the Application
PricePulse uses two separate terminals for its lightweight local mode.
⚙️ Terminal 1 — Start FastAPI Backend
.\.venv\Scripts\Activate.ps1
uvicorn backend.app.main:app --reload
📊 Terminal 2 — Start Streamlit Frontend
.\.venv\Scripts\Activate.ps1
streamlit run frontend\app.py
🌐 Access the Application
Service	URL
📊 Streamlit Dashboard	http://localhost:8501
⚙️ FastAPI Backend	http://127.0.0.1:8000
📖 API Documentation	http://127.0.0.1:8000/docs
❤️ Health Check	http://127.0.0.1:8000/health


🔐 Default Demo Login
Username: admin
Password: ChangeMe123!
⚠️ Security Note: Change the default credentials in the .env file before sharing or deploying the application.

⚡ Real-Time Event Processing
PricePulse also supports an event-driven execution mode using Apache Kafka and Redis.

This mode enables event-based monitoring of:
- Orders and sales activity.
- Product updates.
- Inventory changes.
- Competitor price observations.
- Flash-sale activity.
🐳 Start Docker Services
Make sure Docker Desktop is installed and running.
docker compose up --build -d
Check running containers:
docker compose ps
Monitor the background event-processing worker:
docker compose logs -f worker
Open the dashboard:

http://localhost:8501
🔄 Event Processing Workflow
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
✨ Real-Time Capabilities
- Kafka-based event publishing.
- Background event consumption.
- Redis-based five-minute rolling order windows.
- Flash-sale alerts based on configured thresholds.
- Dashboard refresh every five seconds when Live dashboard refresh is enabled.
Stop Docker Services
docker compose down
Alternatively, use the Windows shortcut:
run_realtime_windows.bat
Note: The standard run_windows.bat starts the lightweight local API and dashboard. Kafka and Redis event processing require the Docker Compose stack.

🔄 How PricePulse Works
The main application workflow:
1. Sign In — Access the PricePulse workspace.
2. Add Products — Enter SKU, cost, current price, price limits, stock, and competitor reference price.
3. Track Competitors — Record competitor price observations.
4. Manage Orders — Record orders and update sales history and inventory.
5. Train ML Models — Train or retrain demand models and review MAE, RMSE, and R².
6. Generate Recommendations — Select a profit, revenue, or balanced pricing objective.
7. Review & Approve — Evaluate recommendations and explicitly approve price changes.
8. Analyze Performance — Use the simulator, inventory, alerts, price history, and monitoring pages.
🧠 Machine Learning & Pricing Intelligence
PricePulse integrates machine learning and optimization techniques to support pricing decisions.
Component	Purpose
🌳 Random Forest	Demand estimation using historical product and sales features.
🚀 XGBoost	Gradient-boosted demand prediction.
📉 Price Elasticity	Estimates the association between price changes and demand.
⚖️ Price Optimization	Evaluates candidate prices against business objectives and constraints.
🔍 Competitor Intelligence	Uses recorded competitor price observations.
🚨 Flash Sale Detection	Identifies unusual order activity through rolling event windows.


🎯 Pricing Objectives
The recommendation engine supports three objectives:
Objective	Description
💰 Profit Optimization	Focus on improving estimated profit.
📈 Revenue Optimization	Focus on estimated revenue.
⚖️ Balanced Optimization	Balance revenue and profit considerations.


🛡️ Pricing Safeguards
- Cost-floor protection.
- Minimum and maximum price limits.
- Inventory-aware recommendations.
- Maximum price movement constraints.
- Out-of-stock product exclusion.
- Explicit approval before price changes.
- Automatic price application disabled by default.
📁 Project Structure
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
📊 Data & Database
PricePulse uses SQLite for local application persistence.
File / Directory	Description
pricepulse.db	Main application database.
data/generated/sales_training.csv	Synthetic sales training observations.
data/generated/products.csv	Generated product catalogue seed data.
ml_models/saved_models/	Trained model artifacts and metadata.


Database Information
The database stores application information including:
- Products and inventory.
- Orders and sales history.
- Competitor observations.
- Pricing recommendations.
- Price history.
- Alerts and model metrics.
- User records.
🧪 Testing
Run automated tests from the project root:
.\.venv\Scripts\Activate.ps1
pytest -q
⚠️ Implementation Scope & Limitations
PricePulse is a local academic implementation intended to demonstrate an intermediate-level dynamic pricing workflow.

Important limitations:
- Training observations are synthetic and intended for demonstration.
- Model demand estimates are not guaranteed optimal market prices.
- Elasticity estimates are associational and do not establish causal price response.
- Competitor observations are entered through the API/UI or generated for demonstration.
- No live Amazon or Flipkart price feed is assumed.
- Cloud AWS deployment, live third-party competitor APIs, customer clickstream ingestion, reinforcement learning, Apache Flink production processing, and sub-second production SLAs are not enabled in this local build.
For more information, refer to:
- docs/REALTIME_ARCHITECTURE.md
- docs/IMPLEMENTATION_SCOPE.md
🔮 Future Enhancements
Potential next-stage integrations include:
- 🌐 Live competitor price API integrations.
- ☁️ Cloud deployment on AWS.
- 👥 Customer clickstream ingestion.
- 📊 Advanced demand forecasting.
- 🤖 Reinforcement learning for adaptive pricing.
- ⚡ Apache Flink-based stream processing.
- 📡 Production-grade monitoring and scalability.
🎓 Project Information
Detail	Information
Project Name	PricePulse
Project Title	Adaptive Dynamic Pricing & Revenue Optimization Engine
Domain	Artificial Intelligence, Machine Learning, E-Commerce & Data Analytics
Application Type	Full-Stack Web Application
Purpose	Academic and educational implementation of intelligent pricing and revenue optimization


<p align="center">
  <img src="https://img.shields.io/badge/Powered%20By-AI%20%26%20Machine%20Learning-2563EB?style=for-the-badge" alt="Powered by AI">
</p><h3 align="center">⚡ PricePulse</h3><p align="center">
  <strong>Turning Market Data into Smarter Pricing Decisions.</strong>
  <br>
  <em>Forecast Smarter. Price Better. Optimize Revenue.</em>
</p><p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>
