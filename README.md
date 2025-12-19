# 📊 Inventory Forecasting System

**AI-Powered Supply Chain Optimization using PySpark**

Predict inventory needs based on sales patterns, seasonal trends, and holiday impacts to optimize stock levels and prevent stockouts or overstocking.

---

## 🎯 Project Overview

This project uses PySpark for big data processing and machine learning to forecast inventory demand. It analyzes historical sales data, identifies seasonal patterns, and generates optimal stock level recommendations.

### **Key Features**
- ✅ Time series forecasting using PySpark MLlib
- ✅ Seasonal decomposition and trend analysis
- ✅ Holiday impact modeling
- ✅ Safety stock and reorder point calculations
- ✅ Economic Order Quantity (EOQ) optimization
- ✅ Real-time alerts for stock issues
- ✅ Interactive web dashboard with charts
- ✅ Sample dataset with 5,000 transactions

---

## 📁 Project Structure

```
Inventory_Forcasting/
│
├── data/
│   ├── raw/
│   │   └── sales_data.csv          # 5000 rows, 25 columns
│   ├── processed/                  # Processed data cache
│   └── output/                     # Forecast results & alerts
│
├── src/
│   ├── data_processing/
│   │   ├── data_loader.py          # Load and validate data
│   │   └── data_cleaner.py         # Clean and aggregate data
│   │
│   ├── features/
│   │   ├── seasonal_features.py    # Seasonal patterns
│   │   ├── holiday_features.py     # Holiday impact features
│   │   └── trend_features.py       # Lag, rolling, growth features
│   │
│   ├── models/
│   │   ├── forecaster.py           # ML forecasting model
│   │   └── optimizer.py            # Stock optimization
│   │
│   └── utils/
│       └── spark_config.py         # Spark session management
│
├── frontend/
│   ├── index.html                  # Dashboard UI
│   ├── styles.css                  # Styling
│   └── script.js                   # Interactive features
│
├── config/
│   └── config.yaml                 # Configuration parameters
│
├── main.py                         # Main execution script
├── generate_dataset.py             # Dataset generator
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

---

## 🚀 Getting Started

### **Prerequisites**

1. **Python 3.8+**
2. **Java 8 or 11** (required for PySpark)
   - Download: https://www.oracle.com/java/technologies/downloads/
   - Set `JAVA_HOME` environment variable

3. **PySpark 3.4+**

### **Installation**

1. **Clone or navigate to the project directory:**
   ```powershell
   cd c:\Users\hyper\Desktop\project\Inventory_Forcasting
   ```

2. **Install Python dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Verify Java installation:**
   ```powershell
   java -version
   ```
   Should show Java 8 or 11.

4. **Generate sample dataset** (already done):
   ```powershell
   python generate_dataset.py
   ```

---

## 💻 Usage

### **Run the Forecasting Pipeline**

Execute the main script to process data, train models, and generate forecasts:

```powershell
python main.py
```

**Output:**
- Daily demand predictions: `data/output/predicted_demand_daily.csv`
- Weekly forecasts: `data/output/predicted_demand_weekly.csv`
- Optimal stock levels: `data/output/optimal_stock_levels.csv`
- Alerts: `data/output/inventory_alerts.csv`
- JSON files for dashboard: `data/output/*.json`

### **View the Dashboard**

Open the HTML dashboard in your browser:

```powershell
# Open in default browser
start frontend/index.html
```

Or simply double-click `frontend/index.html`.

---

## 📊 Dataset Information

### **Generated Dataset: `sales_data.csv`**

- **Rows:** 5,000 transactions
- **Columns:** 25 features
- **Date Range:** January 2023 - December 2025
- **Products:** 20 unique products across 6 categories
- **Stores:** 8 locations

### **Key Columns:**

| Column | Description |
|--------|-------------|
| `transaction_id` | Unique transaction identifier |
| `product_id` | Product identifier (P001-P020) |
| `product_name` | Product name |
| `product_category` | Category (Electronics, Clothing, Food, etc.) |
| `transaction_date` | Date of sale (YYYY-MM-DD) |
| `quantity_sold` | Units sold |
| `unit_price` | Price per unit |
| `total_sales` | Total revenue |
| `current_stock_level` | Inventory at transaction time |
| `is_holiday` | Holiday indicator (0/1) |
| `holiday_name` | Name of holiday |
| `season` | Season (Winter, Spring, Summer, Fall) |
| `is_weekend` | Weekend flag (0/1) |
| `promotion_active` | Promotion flag (0/1) |
| `weather_condition` | Weather (Sunny, Rainy, etc.) |

---

## 🧮 Forecasting Methodology

### **1. Feature Engineering**

**Lag Features:**
- Sales from previous 7, 14, 30 days

**Rolling Statistics:**
- 7-day, 14-day, 30-day moving averages
- Rolling standard deviation

**Seasonal Features:**
- Seasonal indices (Winter/Spring/Summer/Fall)
- Fourier features for cyclical patterns
- Month-based features

**Holiday Features:**
- Pre-holiday indicators (7 days before)
- Post-holiday indicators (7 days after)
- Holiday type categorization

**Growth Features:**
- Week-over-week change
- Month-over-month change
- Demand volatility

### **2. Model Training**

**Algorithm:** Linear Regression / Gradient Boosted Trees
- Input: Engineered features
- Output: Predicted daily demand per product
- Evaluation: RMSE, MAE, R², MAPE

### **3. Stock Optimization**

**Safety Stock:**
```
SS = Z × σ × √L
```
- Z = Service level z-score (1.645 for 95%)
- σ = Demand standard deviation
- L = Lead time (7 days)

**Reorder Point:**
```
ROP = (Avg Daily Demand × Lead Time) + Safety Stock
```

**Economic Order Quantity:**
```
EOQ = √(2DS/H)
```
- D = Annual demand
- S = Ordering cost ($50)
- H = Holding cost (25% of unit price)

**Optimal Stock Level:**
```
Optimal = Avg Demand × (Lead Time + Review Period) + Safety Stock
```

---

## 📈 Dashboard Features

The web dashboard (`frontend/index.html`) provides:

### **Summary Cards**
- Total products tracked
- Current stock value
- Forecast accuracy (R² score)
- Critical alerts count

### **Interactive Charts**
- 📈 12-week demand forecast with confidence intervals
- 🔄 Seasonal trend analysis
- 📊 Category performance breakdown
- 🌡️ Stock status distribution

### **Filters**
- Filter by product category
- Filter by stock status (Optimal/Understock/Overstock/Critical)
- Search products by name or ID

### **Alerts Panel**
- **CRITICAL:** Stockout predicted within 7 days
- **MEDIUM:** Stock below optimal level
- **LOW:** Overstock detected

### **Data Table**
- Product-level stock metrics
- Export to CSV functionality

---

## ⚙️ Configuration

Edit `config/config.yaml` to customize:

```yaml
forecasting:
  forecast_horizon_weeks: 12      # Weeks to forecast ahead
  confidence_level: 0.95           # 95% confidence intervals
  seasonality_period: 52           # Weekly seasonality

stock_optimization:
  service_level: 0.95              # 95% service level
  holding_cost_percentage: 0.25    # 25% holding cost
  ordering_cost: 50.0              # $50 per order
  lead_time_days: 7                # 7-day lead time

alerts:
  low_stock_threshold: 0.3         # Alert at 30% of optimal
  overstock_threshold: 2.0         # Alert at 200% of optimal
  critical_days_threshold: 7       # Alert if <7 days to stockout
```

---

## 📤 Output Files

### **1. Predicted Demand (Daily)**
`data/output/predicted_demand_daily.csv`
- Daily predictions for each product
- Actual vs predicted quantities
- Seasonal indices

### **2. Weekly Forecast**
`data/output/predicted_demand_weekly.csv`
- 12-week ahead forecast
- Confidence intervals (low/high)
- Week numbers and years

### **3. Optimal Stock Levels**
`data/output/optimal_stock_levels.csv`
- Current stock vs optimal stock
- Reorder points
- Safety stock levels
- Stock status (OPTIMAL/UNDERSTOCK/OVERSTOCK/CRITICAL)
- Days until stockout

### **4. Inventory Alerts**
`data/output/inventory_alerts.csv`
- Alert type (LOW_STOCK_WARNING, STOCKOUT_PREDICTED, OVERSTOCK_ALERT)
- Severity (HIGH/MEDIUM/LOW)
- Recommended order quantity
- Priority ranking

---

## 🔧 Troubleshooting

### **Java Not Found Error**
```
Ensure JAVA_HOME is set:
set JAVA_HOME=C:\Program Files\Java\jdk-11.0.x
```

### **PySpark Installation Issues**
```powershell
pip install --upgrade pyspark
```

### **Memory Issues**
Reduce data or increase memory in `src/utils/spark_config.py`:
```python
.config("spark.driver.memory", "8g")
.config("spark.executor.memory", "8g")
```

### **Dashboard Not Loading**
- Ensure all files are in `frontend/` folder
- Check browser console for errors
- Use a modern browser (Chrome, Firefox, Edge)

---

## 📊 Model Performance

Expected performance metrics:
- **R² Score:** 0.85 - 0.95
- **MAPE:** 10% - 20%
- **RMSE:** Varies by product

---

## 🛠️ Extending the Project

### **Add New Features**
1. Weather impact analysis
2. Promotion effectiveness
3. Customer demographics
4. Competitor pricing

### **Improve Models**
1. Try different algorithms (Random Forest, XGBoost)
2. Hyperparameter tuning
3. Ensemble methods
4. Deep learning (LSTM for time series)

### **Enhanced Dashboard**
1. Real-time data updates
2. Backend API (Flask/FastAPI)
3. User authentication
4. Custom date range selection

---

## 📝 License

This project is for educational and demonstration purposes.

---

## 👨‍💻 Author

Created as a comprehensive inventory forecasting solution using PySpark.

---

## 📚 Resources

- [PySpark Documentation](https://spark.apache.org/docs/latest/api/python/)
- [PySpark MLlib Guide](https://spark.apache.org/docs/latest/ml-guide.html)
- [Inventory Optimization Best Practices](https://www.investopedia.com/terms/i/inventory-management.asp)

---

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Big data processing with PySpark
- ✅ Time series forecasting
- ✅ Feature engineering for ML
- ✅ Supply chain optimization
- ✅ Full-stack development (Backend + Frontend)
- ✅ Data visualization
- ✅ Production-ready code structure

---

**Happy Forecasting! 📊🚀**
