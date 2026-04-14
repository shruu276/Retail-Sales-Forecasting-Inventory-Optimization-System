# 🛒 Retail Sales Forecasting & Inventory Optimization System

## 🚀 Project Overview
This project simulates a **Retail Sales Forecasting & Inventory Optimization System**, exactly as used by massive retailers like D-Mart, Amazon, and Walmart. The system tackles two critical supply chain problems:
1. **Preventing Overstock**: Keeping excess inventory limits cash flow and increases storage costs.
2. **Preventing Stockouts**: Lack of inventory means missed sales and dissatisfied customers.

By leveraging machine learning based forecasting (XGBoost), this project predicts future sales and applies continuous-review inventory models (Safety Stock, Reorder Point) to minimize costs while maximizing product availability.

## 💼 Industry Relevance & Business Value
Retail margins are notoriously thin. Accurate demand forecasting coupled with data-driven supply chain management makes the difference between a profitable retail giant and a struggling business. 
- **Business Value:** Automates replenishment decisions, significantly improves profit margins by reducing holding costs, and guarantees 95%+ service levels for fast-moving goods.

## 🛠️ Tech Stack
- **Language**: Python 3
- **Data Manipulation**: Pandas, NumPy
- **Machine Learning**: Scikit-Learn, XGBoost
- **Data Visualization**: Matplotlib, Seaborn
- **Dashboard interface**: Streamlit

## 🏗️ Architecture
1. **Synthetic Data Generation**: Simulates realistic daily transactional retail data including categorical breakdowns and seasonal/weekend demand bumps.
2. **Feature Engineering**: Incorporates Time-based features (Month, Day of Week, IsWeekend) and Lag features.
3. **Forecasting Model**: An XGBoost Regressor trained on historical sales to predict future daily demand.
4. **Inventory Logic Module**: Uses predicted demand to compute **Safety Stock** and **Reorder Points** based on Lead Time and Service Level thresholds.
5. **Streamlit App**: Provides an interactive dashboard for stakeholders to view metrics and replenishment alerts in real time.

## 📂 Folder Structure
```text
Retail-Sales-Forecasting/
│
├── data/                               # Synthetic data, forecasts, and inventory logic outputs
├── notebooks/                          # Jupyter Notebooks for Exploratory Data Analysis (EDA)
├── src/                                # Core logic
│   ├── data_generator.py               # Generates simulated transactions
│   ├── forecasting.py                  # Trains XGBoost and outputs predictions
│   └── inventory.py                    # Calculates safety stock & reorder constraints
├── app/                                # Streamlit User Interface
│   └── app.py                          # Dashboard code
├── models/                             # Serialized ML models (.pkl)
├── .gitignore                          # Git exclusions
├── requirements.txt                    # Project dependencies
└── README.md                           # Documentation
```

## ⚙️ Installation & Running Locally

### Step 1: Clone the repository
```bash
git clone https://github.com/YourUsername/Retail-Sales-Forecasting-System.git
cd Retail-Sales-Forecasting-System
```

### Step 2: Create a Virtual Environment & Install Dependencies
**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Step 3: Run the Pipeline execution
Run these sequential scripts to simulate data, train the model, and calculate inventory metrics:
```bash
python src/data_generator.py
python src/forecasting.py
python src/inventory.py
```

### Step 4: Launch the Dashboard
```bash
streamlit run app/app.py
```

## 📸 Screenshots
*(Hint to user: Save your screenshots inside an `images/` directory and uncomment below to display)*
- **Dashboard View**: `![Dashboard view](images/dashboard.png)`
- **Forecasting View**: `![Forecast View](images/forecast.png)`
- **Inventory Metrics**: `![Inventory Alerts](images/inventory_alerts.png)`

## 🎯 Learning Outcomes
Through this project, I demonstrated functional competence in **Time Series Forecasting, Feature Engineering, Supply Chain Mathematics, and End-to-End Application Delivery** via Streamlit. 

## 🔮 Future Improvements
- Combine the model with **Promotional / Holiday Calendars** (e.g., Black Friday modifiers).
- Perform Price Elasticity modeling to correlate discounts with demand peaks.
- Integrate Deep Learning (LSTMs) for significantly longer sequential dependencies.
- Embed Weather API data to see how weather patterns influence specific retail categories.

---
**Author**: [Your Name]  
**LinkedIn**: [Your Profile URL]
