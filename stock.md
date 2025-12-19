# Project: AI-Powered Inventory Forecasting System

This document outlines the requirements and technical specifications for building an AI-powered inventory forecasting system. The goal is to create a robust, scalable application that can predict inventory needs, optimize stock levels, and provide actionable insights through an interactive web dashboard.

## 1. Core Objective

To develop a full-stack application that uses historical sales data to forecast future demand, helping businesses minimize stockouts, reduce overstocking, and improve overall supply chain efficiency.

## 2. Key Features

### Backend (Data Processing & ML)
- **Data Ingestion:** Load and validate sales data from CSV files.
- **Data Cleaning:** Handle missing values, remove duplicates, and correct data types.
- **Feature Engineering:** Create time-based features (lags, rolling averages), seasonal indicators, and holiday impacts.
- **Machine Learning Model:** Train a time series forecasting model (e.g., Linear Regression, GBT) using PySpark MLlib to predict daily product demand.
- **Stock Optimization:**
    - Calculate **Safety Stock** to buffer against demand uncertainty.
    - Determine **Reorder Points** to trigger new inventory orders.
    - Compute **Economic Order Quantity (EOQ)** to find the optimal order size.
- **Alerting System:** Generate alerts for critical stock situations (e.g., low stock, potential stockout, overstock).
- **Data Export:** Save all outputs (forecasts, optimized levels, alerts) to CSV and JSON formats for the frontend.

### Frontend (Web Dashboard)
- **Multi-Page Interface:** A single-page application (SPA) with different sections for:
    - **Dashboard:** An overview of key metrics, charts, and recent alerts.
    - **Data Upload:** A user-friendly interface to upload new sales data.
    - **Forecasting:** Detailed forecast visualizations and controls.
    - **Optimization:** View and adjust stock optimization parameters.
    - **Alerts:** A dedicated page to view and filter all inventory alerts.
    - **Analytics:** Advanced charts for deeper insights.
    - **Settings:** Configuration options for the system.
- **Interactive Visualizations:** Use Chart.js to display:
    - Demand forecast trends with confidence intervals.
    - Seasonal patterns and category-wise sales distribution.
    - Stock status overview (optimal, understock, overstock).
- **Data Tables:** Display detailed product-level data for forecasts and stock levels.
- **Responsive Design:** The dashboard must be accessible and usable on various devices, including desktops and tablets.
- **Modern UI/UX:** A clean, professional, and intuitive user interface with smooth navigation (sidebar, hamburger menu).

## 3. Technical Stack

- **Backend Language:** Python (3.8+)
- **Core Engine:** Apache Spark (PySpark 3.4+) for distributed data processing and machine learning.
- **Libraries:**
    - `pandas` & `numpy` for data manipulation.
    - `scikit-learn` for supplementary ML tasks.
    - `PyYAML` for configuration management.
- **Frontend:**
    - **HTML5:** For the structure of the web pages.
    - **CSS3:** For styling, layout (Flexbox/Grid), and responsive design.
    - **JavaScript (ES6+):** For interactivity, DOM manipulation, and chart rendering.
- **Visualization Library:** `Chart.js` (v4.x) for creating interactive charts.
- **CSV Parsing:** `PapaParse` for efficient in-browser CSV file handling.

## 4. Project Structure

A modular and organized project structure is required for maintainability.

```
/
├── config/
│   └── config.yaml         # System configuration (e.g., model params, thresholds)
├── data/
│   ├── raw/                # Raw input data (e.g., sales_data.csv)
│   ├── processed/          # Intermediate processed data
│   └── output/             # Final output files (CSV, JSON)
├── frontend/
│   ├── index.html          # Main HTML file for the SPA
│   ├── styles.css          # All CSS styles
│   └── script.js           # All JavaScript logic
├── src/
│   ├── data_processing/    # Modules for loading and cleaning data
│   ├── features/           # Modules for feature engineering
│   ├── models/             # Modules for forecasting and optimization
│   └── utils/              # Utility scripts (e.g., Spark session setup)
├── main.py                 # Main script to run the entire backend pipeline
├── generate_dataset.py     # Script to create a sample dataset
├── requirements.txt        # List of all Python dependencies
└── README.md               # Project documentation
```

## 5. Implementation Details

### Data Generation
- A script (`generate_dataset.py`) should create a realistic sample dataset of at least 5,000 rows.
- The dataset should include columns like `transaction_id`, `product_id`, `product_name`, `category`, `transaction_date`, `quantity_sold`, `unit_price`, and `current_stock_level`.

### Backend Pipeline (`main.py`)
1.  **Initialize Spark:** Set up a Spark session.
2.  **Load & Validate:** Read the raw data and check for required columns and formats.
3.  **Clean & Aggregate:** Process the data, aggregating it to daily sales per product.
4.  **Engineer Features:** Apply all feature engineering steps.
5.  **Train Model:** Split data into training and testing sets, train the forecaster, and evaluate its performance (R² score).
6.  **Generate Forecasts:** Predict demand on the entire dataset and generate a future weekly forecast.
7.  **Optimize Stock:** Run the optimization calculations.
8.  **Generate Alerts:** Create alerts based on the optimization results.
9.  **Save Outputs:** Write all results to the `data/output/` directory.

### Frontend Logic (`script.js`)
- **Page Management:** A `showPage()` function to toggle the visibility of different page sections.
- **Data Loading:** Asynchronously fetch the JSON output files (`optimal_stock_levels.json`, `inventory_alerts.json`) to populate the dashboard.
- **Chart Rendering:** Functions to set up and update all charts using data from the loaded JSON files.
- **Interactivity:** Event listeners for buttons, filters, and navigation links.
- **File Handling:** Logic to handle drag-and-drop CSV uploads, parse the file, and display a preview.

## 6. Getting Started and Usage

- **Prerequisites:** Python 3.8+, Java 8/11 (for Spark).
- **Installation:** Install dependencies from `requirements.txt`.
- **Execution:**
    1.  Run `python generate_dataset.py` to create the sample data.
    2.  Run `python main.py` to execute the backend pipeline.
    3.  Open `frontend/index.html` in a web browser to view the dashboard.
