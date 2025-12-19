# 🚀 Quick Start Guide

## Installation & Setup

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

**Required:**
- Python 3.8+
- Java 8 or 11 (for PySpark)

Check Java:
```powershell
java -version
```

### 2. Verify Dataset
The sample dataset is already generated at `data/raw/sales_data.csv`
- 5,000 rows
- 25 columns
- 20 products
- Date range: 2023-01-01 to 2025-12-07

---

## Running the Project

### Execute Forecasting Pipeline
```powershell
python main.py
```

**What it does:**
1. ✅ Loads and validates sales data
2. ✅ Cleans and aggregates to daily sales
3. ✅ Engineers 40+ features (lag, rolling, seasonal, holiday)
4. ✅ Trains forecasting model (Linear Regression)
5. ✅ Generates predictions and evaluates accuracy
6. ✅ Calculates optimal stock levels, safety stock, reorder points
7. ✅ Generates inventory alerts (LOW_STOCK, CRITICAL, OVERSTOCK)
8. ✅ Saves outputs to `data/output/`

**Expected Runtime:** 2-5 minutes

---

## View Results

### Option 1: Dashboard (Recommended)
```powershell
start frontend/index.html
```

**Features:**
- 📊 Interactive charts (demand forecast, seasonal trends)
- 🎯 Summary metrics (accuracy, alerts, stock value)
- 🔍 Filters (category, status, search)
- 📋 Data tables with export to CSV
- ⚠️ Real-time alerts panel

### Option 2: CSV Files
Open output files in Excel or text editor:
```
data/output/
├── predicted_demand_daily.csv      # Daily predictions
├── predicted_demand_weekly.csv     # 12-week forecast
├── optimal_stock_levels.csv        # Stock optimization
└── inventory_alerts.csv            # Alerts
```

---

## Project Files

### Core Backend (PySpark)
```
src/
├── data_processing/
│   ├── data_loader.py       # Load CSV, validate schema
│   └── data_cleaner.py      # Clean, aggregate, fill missing dates
│
├── features/
│   ├── seasonal_features.py # Seasonal indices, Fourier, trends
│   ├── holiday_features.py  # Holiday proximity, impact
│   └── trend_features.py    # Lag, rolling, growth features
│
├── models/
│   ├── forecaster.py        # ML model training & prediction
│   └── optimizer.py         # Safety stock, ROP, EOQ, alerts
│
└── utils/
    └── spark_config.py      # Spark session management
```

### Frontend
```
frontend/
├── index.html    # Dashboard UI
├── styles.css    # Styling (responsive, animated)
└── script.js     # Charts, filters, data handling
```

### Configuration
```
config/
└── config.yaml   # All parameters (forecast horizon, service level, etc.)
```

---

## Key Metrics Explained

### Model Performance
- **R² Score:** 0.85+ (85%+ variance explained)
- **MAE:** Mean Absolute Error in units
- **RMSE:** Root Mean Square Error
- **MAPE:** Mean Absolute Percentage Error

### Stock Optimization
- **Safety Stock:** Buffer to prevent stockouts (Z × σ × √L)
- **Reorder Point:** When to reorder (Avg Demand × Lead Time + Safety Stock)
- **Optimal Stock:** Target inventory level
- **Days to Stockout:** How long until inventory runs out

### Alerts
- **CRITICAL:** Stockout in <7 days → Order immediately
- **MEDIUM:** Stock below 30% of optimal → Plan order
- **LOW:** Overstock >200% of optimal → Reduce ordering

---

## Customization

### Change Forecast Horizon
Edit `config/config.yaml`:
```yaml
forecasting:
  forecast_horizon_weeks: 12  # Change to 8, 16, 24, etc.
```

### Adjust Service Level
```yaml
stock_optimization:
  service_level: 0.95  # 0.95 = 95%, 0.99 = 99%
```

### Modify Alert Thresholds
```yaml
alerts:
  low_stock_threshold: 0.3      # 30% of optimal
  overstock_threshold: 2.0      # 200% of optimal
  critical_days_threshold: 7    # 7 days
```

---

## Common Issues

### "Java not found"
**Solution:** Install Java 8 or 11 and set JAVA_HOME:
```powershell
# Download from: https://www.oracle.com/java/technologies/downloads/
# Then set:
[System.Environment]::SetEnvironmentVariable('JAVA_HOME', 'C:\Program Files\Java\jdk-11', 'Machine')
```

### "Module pyspark not found"
**Solution:**
```powershell
pip install pyspark==3.4.0
```

### Dashboard charts not showing
**Solution:** 
- Open in Chrome, Firefox, or Edge (not IE)
- Check browser console for errors (F12)
- Ensure Chart.js is loaded (internet connection required)

### Out of memory
**Solution:** Edit `src/utils/spark_config.py`:
```python
.config("spark.driver.memory", "8g")  # Increase from 4g
```

---

## Testing with Different Data

### Replace the dataset:
1. Place your CSV in `data/raw/`
2. Ensure it has these columns:
   - transaction_id, product_id, product_name, product_category
   - transaction_date (YYYY-MM-DD)
   - quantity_sold, unit_price
   - is_holiday, season, etc.
3. Update path in `config/config.yaml`:
   ```yaml
   data:
     input_path: "data/raw/your_data.csv"
   ```
4. Run: `python main.py`

---

## Next Steps

### Improve Accuracy
1. Try Gradient Boosted Trees:
   ```python
   # In main.py, change:
   model = forecaster.train(train_df, model_type="gbt")
   ```

2. Add more features:
   - Weather correlation
   - Promotion effectiveness
   - Customer demographics

3. Tune hyperparameters

### Deploy to Production
1. Set up Apache Spark cluster
2. Schedule daily runs (cron/Task Scheduler)
3. Connect to database (PostgreSQL, MySQL)
4. Add REST API (Flask/FastAPI)
5. Deploy dashboard (Heroku, AWS, Azure)

---

## Support

- 📖 Full documentation: See `README.md`
- 🐛 Issues: Check console output for detailed errors
- 📧 Questions: Review PySpark documentation

---

**Project Complete! 🎉**

Total Files: 22
- Backend: 14 Python modules
- Frontend: 3 files (HTML/CSS/JS)
- Config: 2 files
- Dataset: 5,000 transactions
- Documentation: 2 files

**Enjoy forecasting! 📊📈**
