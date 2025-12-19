"""
Run Inventory Forecasting with Active Spark UI
This script runs the full forecasting pipeline while keeping the Spark UI accessible
"""
import sys
import os
import time
from datetime import datetime

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.utils.spark_config import SparkConfig
from src.data_processing.data_loader import load_sales_data, validate_data, print_validation_report
from src.data_processing.data_cleaner import clean_sales_data, aggregate_daily_sales
from src.features.seasonal_features import (add_seasonal_indices, add_month_features, 
                                           add_trend_features)
from src.features.holiday_features import (add_holiday_proximity_features, add_holiday_type_features,
                                          add_holiday_category_interaction)
from src.features.trend_features import (add_lag_features, add_rolling_features, 
                                        add_growth_features, add_volatility_features)
from src.models.forecaster import InventoryForecaster
from src.models.optimizer import StockOptimizer


def generate_alerts(df, config):
    """Generate alerts for inventory management"""
    from pyspark.sql.functions import col, when, lit, concat, current_timestamp
    from pyspark.sql.window import Window
    
    alerts_config = config['alerts']
    
    # Get latest record per product
    latest_df = df.withColumn("row_num", Window.partitionBy("product_id").orderBy(col("transaction_date").desc()).rowNumber()) \
                  .filter(col("row_num") == 1)
    
    # Low stock alerts
    low_stock = latest_df.filter(col("stock_status") == "UNDERSTOCK") \
                         .select(
                             "product_id",
                             "product_name",
                             lit("LOW_STOCK_WARNING").alias("alert_type"),
                             lit("MEDIUM").alias("severity"),
                             concat(lit("Stock level below optimal for "), col("product_name")).alias("message"),
                             col("days_until_stockout"),
                             (col("optimal_stock_level") - col("avg_stock_level")).alias("recommended_order_qty"),
                             lit(2).alias("priority")
                         )
    
    # Critical stockout alerts
    critical_stock = latest_df.filter(col("stock_status") == "CRITICAL") \
                              .select(
                                  "product_id",
                                  "product_name",
                                  lit("STOCKOUT_PREDICTED").alias("alert_type"),
                                  lit("HIGH").alias("severity"),
                                  concat(lit("CRITICAL: Stockout predicted in "), 
                                        col("days_until_stockout").cast("string"), 
                                        lit(" days for "), col("product_name")).alias("message"),
                                  col("days_until_stockout"),
                                  col("optimal_stock_level").alias("recommended_order_qty"),
                                  lit(1).alias("priority")
                              )
    
    # Overstock alerts
    overstock = latest_df.filter(col("stock_status") == "OVERSTOCK") \
                         .select(
                             "product_id",
                             "product_name",
                             lit("OVERSTOCK_ALERT").alias("alert_type"),
                             lit("LOW").alias("severity"),
                             concat(lit("Excess inventory detected for "), col("product_name")).alias("message"),
                             col("days_until_stockout"),
                             lit(0).alias("recommended_order_qty"),
                             lit(3).alias("priority")
                         )
    
    # Union all alerts
    all_alerts = low_stock.union(critical_stock).union(overstock)
    all_alerts = all_alerts.withColumn("alert_timestamp", current_timestamp())
    all_alerts = all_alerts.orderBy("priority", "product_id")
    
    return all_alerts


def save_outputs(predictions_df, optimization_summary, alerts_df, weekly_forecast, config):
    """Save all outputs to files"""
    output_path = config['data']['output_path']
    
    print("Saving outputs...")
    
    # Save predicted demand (daily)
    predictions_df.select(
        "product_id",
        "product_name",
        "product_category",
        "transaction_date",
        "daily_quantity_sold",
        "prediction",
        "seasonal_index",
        "is_holiday"
    ).coalesce(1).write.mode("overwrite").csv(f"{output_path}predicted_demand_daily.csv", header=True)
    print(f"  ✓ Daily predictions saved")
    
    # Save weekly forecast
    if weekly_forecast:
        weekly_forecast.coalesce(1).write.mode("overwrite").csv(f"{output_path}predicted_demand_weekly.csv", header=True)
        print(f"  ✓ Weekly forecast saved")
    
    # Save optimization summary
    optimization_summary.coalesce(1).write.mode("overwrite").csv(f"{output_path}optimal_stock_levels.csv", header=True)
    print(f"  ✓ Optimal stock levels saved")
    
    # Save alerts
    alerts_df.coalesce(1).write.mode("overwrite").csv(f"{output_path}inventory_alerts.csv", header=True)
    print(f"  ✓ Alerts saved")
    
    # Save JSON for frontend
    try:
        optimization_pd = optimization_summary.toPandas()
        alerts_pd = alerts_df.toPandas()
        
        optimization_pd.to_json(f"{output_path}optimal_stock_levels.json", orient="records", indent=2)
        alerts_pd.to_json(f"{output_path}inventory_alerts.json", orient="records", indent=2)
        print(f"  ✓ JSON files generated")
    except Exception as e:
        print(f"  ⚠ Warning: Could not generate JSON files: {e}")
    
    print("✓ All outputs saved!\n")


def main():
    """Main execution function"""
    
    print("\n" + "="*70)
    print(" "*10 + "INVENTORY FORECASTING WITH SPARK UI")
    print("="*70 + "\n")
    
    # Use Spark context manager
    with SparkConfig() as (spark, config):
        
        # Get Spark UI URL
        ui_url = spark.sparkContext.uiWebUrl
        print(f"🌐 Spark UI is running at: {ui_url}")
        print(f"   You can monitor job progress in real-time!\n")
        
        # Step 1: Load data
        print("STEP 1: Loading Data")
        print("-" * 70)
        input_path = config['data']['input_path']
        df = load_sales_data(spark, input_path)
        print(f"✓ Loaded {df.count()} transactions\n")
        
        # Step 2: Validate data
        print("STEP 2: Validating Data")
        print("-" * 70)
        validation_report = validate_data(df)
        print_validation_report(validation_report)
        
        # Step 3: Clean and aggregate data
        print("STEP 3: Cleaning and Aggregating Data")
        print("-" * 70)
        df = clean_sales_data(df)
        print("  ✓ Data cleaned")
        
        daily_df = aggregate_daily_sales(df)
        print(f"  ✓ Aggregated to daily sales per product")
        print(f"  ✓ Result: {daily_df.count()} daily records\n")
        
        # Step 4: Feature engineering
        print("STEP 4: Feature Engineering")
        print("-" * 70)
        
        daily_df = add_seasonal_indices(daily_df)
        daily_df = add_month_features(daily_df)
        daily_df = add_trend_features(daily_df)
        print("  ✓ Seasonal features added")
        
        daily_df = add_holiday_proximity_features(daily_df)
        daily_df = add_holiday_type_features(daily_df)
        daily_df = add_holiday_category_interaction(daily_df)
        print("  ✓ Holiday features added")
        
        daily_df = add_lag_features(daily_df, config['features']['lag_periods'])
        daily_df = add_rolling_features(daily_df, config['features']['rolling_windows'])
        daily_df = add_growth_features(daily_df)
        daily_df = add_volatility_features(daily_df)
        print("  ✓ Trend and lag features added")
        
        daily_df = daily_df.cache()
        print(f"  ✓ Feature engineering complete!\n")
        
        # Step 5: Train forecasting model
        print("STEP 5: Training Forecasting Model")
        print("-" * 70)
        forecaster = InventoryForecaster(config)
        
        train_df, test_df = daily_df.randomSplit([0.8, 0.2], seed=42)
        print(f"  ✓ Training set: {train_df.count()} records")
        print(f"  ✓ Test set: {test_df.count()} records")
        
        model = forecaster.train(train_df, model_type="linear")
        
        print("\nEvaluating model...")
        test_predictions = forecaster.predict(test_df)
        metrics = forecaster.evaluate(test_predictions)
        forecaster.print_evaluation(metrics)
        
        # Step 6: Generate predictions
        print("STEP 6: Generating Predictions")
        print("-" * 70)
        predictions_df = forecaster.predict(daily_df)
        print("✓ Predictions generated\n")
        
        print("Generating weekly forecast...")
        weekly_forecast = forecaster.forecast_future(predictions_df, weeks_ahead=12)
        print(f"✓ Weekly forecast generated\n")
        
        # Step 7: Stock optimization
        print("STEP 7: Stock Optimization")
        print("-" * 70)
        optimizer = StockOptimizer(config)
        
        optimized_df = optimizer.calculate_all_metrics(predictions_df)
        optimization_summary = optimizer.generate_optimization_summary(optimized_df)
        
        print("Sample Optimization Results:")
        optimization_summary.show(5, truncate=False)
        
        # Step 8: Generate alerts
        print("\nSTEP 8: Generating Alerts")
        print("-" * 70)
        alerts_df = generate_alerts(optimized_df, config)
        alert_count = alerts_df.count()
        print(f"✓ Generated {alert_count} alerts\n")
        
        if alert_count > 0:
            print("Sample Alerts:")
            alerts_df.show(5, truncate=False)
        
        # Step 9: Save outputs
        print("\nSTEP 9: Saving Outputs")
        print("-" * 70)
        save_outputs(predictions_df, optimization_summary, alerts_df, weekly_forecast, config)
        
        # Final summary
        print("\n" + "="*70)
        print(" "*20 + "EXECUTION COMPLETE!")
        print("="*70)
        print(f"\n✓ Total products analyzed: {predictions_df.select('product_id').distinct().count()}")
        print(f"✓ Forecast horizon: {config['forecasting']['forecast_horizon_weeks']} weeks")
        print(f"✓ Service level: {config['stock_optimization']['service_level']*100}%")
        print(f"✓ Alerts generated: {alert_count}")
        print(f"✓ Model accuracy (R²): {metrics['r2']:.4f}")
        print(f"\n✓ Output files saved to: {config['data']['output_path']}")
        print(f"\n🌐 Spark UI: {ui_url}")
        print("\n" + "="*70 + "\n")
        
        # Keep Spark UI active
        print("⏳ Keeping Spark UI active for monitoring...")
        print("   Press Ctrl+C to stop the session\n")
        
        try:
            while True:
                time.sleep(60)
        except KeyboardInterrupt:
            print("\n\n✓ Stopping Spark session...")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
