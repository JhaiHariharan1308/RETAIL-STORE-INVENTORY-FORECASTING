import time
from pyspark.sql import SparkSession

try:
    print("Attempting to start Spark session on port 4040...")
    spark = SparkSession.builder \
        .appName("SparkUI-Test") \
        .config("spark.ui.port", "4040") \
        .getOrCreate()
    
    ui_url = spark.sparkContext.uiWebUrl
    print(f"Spark UI is running at: {ui_url}")
    print("This session will remain active. Close the terminal to stop it.")
    
    # Keep the script running to keep the UI alive
    while True:
        time.sleep(300)

except Exception as e:
    print(f"An error occurred on port 4040: {e}")
    print("Attempting to start Spark on an available port...")
    try:
        # Let Spark find an available port
        spark = SparkSession.builder.appName("SparkUI-Test-Auto").getOrCreate()
        ui_url = spark.sparkContext.uiWebUrl
        print(f"Spark UI is running at: {ui_url}")
        print("This session will remain active. Close the terminal to stop it.")
        while True:
            time.sleep(300)
    except Exception as e2:
        print(f"Failed to start Spark session on any port: {e2}")
