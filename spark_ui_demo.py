"""
Simple Spark UI Demo - Keep UI Running
Run this to see Spark UI with some sample operations
"""
import time
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, avg, count

print("\n" + "="*70)
print(" "*15 + "SPARK WEB UI DEMO")
print("="*70 + "\n")

# Create Spark session with UI enabled
spark = SparkSession.builder \
    .appName("Inventory_Forecasting_Demo") \
    .master("local[*]") \
    .config("spark.ui.enabled", "true") \
    .config("spark.ui.port", "4040") \
    .config("spark.driver.memory", "2g") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# Get and display UI URL
ui_url = spark.sparkContext.uiWebUrl
print(f"\n{'='*70}")
print(f"🌐 SPARK WEB UI IS RUNNING!")
print(f"{'='*70}")
print(f"   URL: {ui_url}")
print(f"   Open this URL to monitor jobs, stages, tasks, and executors")
print(f"{'='*70}\n")

try:
    # Load the sales data
    print("📊 Loading sales data...")
    df = spark.read.csv("data/raw/sales_data.csv", header=True, inferSchema=True)
    
    print(f"✓ Loaded {df.count()} rows")
    print(f"✓ Columns: {len(df.columns)}")
    
    # Perform some operations to show in Spark UI
    print("\n🔄 Performing data operations (watch in Spark UI)...\n")
    
    # Operation 1: Aggregations by product
    print("  [1/5] Aggregating sales by product...")
    product_sales = df.groupBy("product_id", "product_name") \
        .agg(
            sum("quantity_sold").alias("total_quantity"),
            avg("unit_price").alias("avg_price"),
            count("*").alias("transaction_count")
        )
    product_sales.cache()
    result1 = product_sales.count()
    print(f"        ✓ Processed {result1} products")
    
    # Operation 2: Category analysis
    print("  [2/5] Analyzing by category...")
    category_sales = df.groupBy("product_category") \
        .agg(
            sum("total_sales").alias("total_revenue"),
            avg("quantity_sold").alias("avg_quantity")
        )
    result2 = category_sales.count()
    print(f"        ✓ Analyzed {result2} categories")
    
    # Operation 3: Time-based analysis
    print("  [3/5] Time series aggregation...")
    daily_sales = df.groupBy("transaction_date") \
        .agg(
            sum("total_sales").alias("daily_revenue"),
            count("*").alias("daily_transactions")
        )
    result3 = daily_sales.count()
    print(f"        ✓ Aggregated {result3} days")
    
    # Operation 4: Filter and transform
    print("  [4/5] Filtering high-value transactions...")
    high_value = df.filter(col("total_sales") > 1000)
    result4 = high_value.count()
    print(f"        ✓ Found {result4} high-value transactions")
    
    # Operation 5: Complex join operation
    print("  [5/5] Joining datasets...")
    joined = product_sales.join(df, "product_id", "inner")
    result5 = joined.count()
    print(f"        ✓ Joined {result5} records")
    
    print("\n" + "="*70)
    print("✓ ALL OPERATIONS COMPLETE!")
    print("="*70)
    print(f"\n🌐 Spark UI: {ui_url}")
    print("\nCheck the Spark UI to see:")
    print("  • Jobs Tab: 5 completed jobs")
    print("  • Stages Tab: Multiple stages with tasks")
    print("  • Storage Tab: Cached DataFrames")
    print("  • Executors Tab: Resource usage")
    print("\n⏳ Spark UI will remain active. Press Ctrl+C to exit.\n")
    
    # Keep the session alive
    while True:
        time.sleep(60)
        
except KeyboardInterrupt:
    print("\n\n✓ Stopping Spark session...")
    spark.stop()
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
    spark.stop()
