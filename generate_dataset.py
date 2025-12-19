import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Configuration
NUM_ROWS = 5000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2025, 12, 7)

# Product data
PRODUCTS = [
    ("P001", "Laptop Pro 15", "Electronics"),
    ("P002", "Wireless Mouse", "Electronics"),
    ("P003", "USB-C Cable", "Electronics"),
    ("P004", "Winter Jacket", "Clothing"),
    ("P005", "Running Shoes", "Clothing"),
    ("P006", "T-Shirt Basic", "Clothing"),
    ("P007", "Organic Coffee Beans", "Food"),
    ("P008", "Granola Bars Box", "Food"),
    ("P009", "Green Tea Pack", "Food"),
    ("P010", "Office Chair Deluxe", "Furniture"),
    ("P011", "Standing Desk", "Furniture"),
    ("P012", "LED Desk Lamp", "Furniture"),
    ("P013", "Smartphone X12", "Electronics"),
    ("P014", "Tablet Pro", "Electronics"),
    ("P015", "Summer Dress", "Clothing"),
    ("P016", "Sneakers Sport", "Clothing"),
    ("P017", "Protein Powder", "Food"),
    ("P018", "Vitamin C Tablets", "Health"),
    ("P019", "Yoga Mat", "Sports"),
    ("P020", "Water Bottle Steel", "Sports"),
]

STORES = ["S001", "S002", "S003", "S004", "S005", "S006", "S007", "S008"]
REGIONS = ["North", "South", "East", "West", "Central"]
WEATHER_CONDITIONS = ["Sunny", "Cloudy", "Rainy", "Snowy", "Stormy"]

# Holidays in 2023-2025
HOLIDAYS = {
    "2023-01-01": "New Year's Day",
    "2023-02-14": "Valentine's Day",
    "2023-07-04": "Independence Day",
    "2023-10-31": "Halloween",
    "2023-11-23": "Thanksgiving",
    "2023-12-25": "Christmas",
    "2024-01-01": "New Year's Day",
    "2024-02-14": "Valentine's Day",
    "2024-07-04": "Independence Day",
    "2024-10-31": "Halloween",
    "2024-11-28": "Thanksgiving",
    "2024-12-25": "Christmas",
    "2025-01-01": "New Year's Day",
    "2025-02-14": "Valentine's Day",
    "2025-07-04": "Independence Day",
    "2025-10-31": "Halloween",
    "2025-11-27": "Thanksgiving",
    "2025-12-25": "Christmas",
}

def get_season(month):
    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Spring"
    elif month in [6, 7, 8]:
        return "Summer"
    else:
        return "Fall"

def get_seasonal_multiplier(product_category, season):
    """Seasonal demand multipliers"""
    multipliers = {
        "Electronics": {"Winter": 1.3, "Spring": 1.0, "Summer": 0.9, "Fall": 1.2},
        "Clothing": {"Winter": 1.2, "Spring": 1.1, "Summer": 1.0, "Fall": 1.3},
        "Food": {"Winter": 1.1, "Spring": 1.0, "Summer": 1.2, "Fall": 1.0},
        "Furniture": {"Winter": 0.9, "Spring": 1.2, "Summer": 1.1, "Fall": 1.0},
        "Health": {"Winter": 1.3, "Spring": 1.0, "Summer": 0.9, "Fall": 1.1},
        "Sports": {"Winter": 0.8, "Spring": 1.2, "Summer": 1.4, "Fall": 1.0},
    }
    return multipliers.get(product_category, {}).get(season, 1.0)

def generate_sales_data():
    data = []
    
    # Generate date range
    total_days = (END_DATE - START_DATE).days
    dates = [START_DATE + timedelta(days=i) for i in range(total_days + 1)]
    
    # Generate transactions distributed across dates
    for i in range(NUM_ROWS):
        # Select random date
        transaction_date = random.choice(dates)
        
        # Select random product
        product_id, product_name, product_category = random.choice(PRODUCTS)
        
        # Select random store
        store_id = random.choice(STORES)
        region = random.choice(REGIONS)
        
        # Date attributes
        day_of_week = transaction_date.strftime("%A")
        week_of_year = transaction_date.isocalendar()[1]
        month = transaction_date.month
        quarter = f"Q{(month - 1) // 3 + 1}"
        year = transaction_date.year
        is_weekend = 1 if day_of_week in ["Saturday", "Sunday"] else 0
        
        # Season
        season = get_season(month)
        seasonal_multiplier = get_seasonal_multiplier(product_category, season)
        
        # Holiday
        date_str = transaction_date.strftime("%Y-%m-%d")
        is_holiday = 1 if date_str in HOLIDAYS else 0
        holiday_name = HOLIDAYS.get(date_str, "")
        
        # Base demand based on product type
        base_demand = {
            "Electronics": 15,
            "Clothing": 25,
            "Food": 40,
            "Furniture": 5,
            "Health": 20,
            "Sports": 12,
        }.get(product_category, 10)
        
        # Calculate quantity sold with various factors
        demand_modifier = seasonal_multiplier
        if is_weekend:
            demand_modifier *= 1.2
        if is_holiday:
            demand_modifier *= 1.5
            
        # Add randomness
        quantity_sold = int(base_demand * demand_modifier * random.uniform(0.7, 1.3))
        quantity_sold = max(1, quantity_sold)  # At least 1
        
        # Pricing
        base_prices = {
            "Laptop Pro 15": 1200,
            "Wireless Mouse": 25,
            "USB-C Cable": 15,
            "Winter Jacket": 120,
            "Running Shoes": 80,
            "T-Shirt Basic": 20,
            "Organic Coffee Beans": 15,
            "Granola Bars Box": 8,
            "Green Tea Pack": 10,
            "Office Chair Deluxe": 250,
            "Standing Desk": 400,
            "LED Desk Lamp": 45,
            "Smartphone X12": 900,
            "Tablet Pro": 600,
            "Summer Dress": 60,
            "Sneakers Sport": 70,
            "Protein Powder": 35,
            "Vitamin C Tablets": 12,
            "Yoga Mat": 30,
            "Water Bottle Steel": 25,
        }
        
        unit_price = base_prices.get(product_name, 50)
        
        # Promotions (random 20% chance)
        promotion_active = 1 if random.random() < 0.2 else 0
        discount_percentage = random.choice([5, 10, 15, 20, 25]) if promotion_active else 0
        
        if promotion_active:
            unit_price = unit_price * (1 - discount_percentage / 100)
        
        total_sales = round(unit_price * quantity_sold, 2)
        
        # Stock level (simulated)
        current_stock_level = random.randint(50, 500)
        
        # Weather
        weather_condition = random.choice(WEATHER_CONDITIONS)
        
        # Temperature based on season
        temp_ranges = {
            "Winter": (25, 45),
            "Spring": (50, 70),
            "Summer": (75, 95),
            "Fall": (45, 65),
        }
        temp_range = temp_ranges[season]
        temperature_avg = round(random.uniform(temp_range[0], temp_range[1]), 1)
        
        # Customer count
        customer_count = random.randint(50, 300)
        
        # Create transaction record
        transaction = {
            "transaction_id": f"T{str(i+1).zfill(6)}",
            "product_id": product_id,
            "product_name": product_name,
            "product_category": product_category,
            "store_id": store_id,
            "transaction_date": date_str,
            "quantity_sold": quantity_sold,
            "unit_price": round(unit_price, 2),
            "total_sales": total_sales,
            "current_stock_level": current_stock_level,
            "day_of_week": day_of_week,
            "week_of_year": week_of_year,
            "month": month,
            "quarter": quarter,
            "year": year,
            "is_weekend": is_weekend,
            "is_holiday": is_holiday,
            "holiday_name": holiday_name,
            "season": season,
            "promotion_active": promotion_active,
            "discount_percentage": discount_percentage,
            "weather_condition": weather_condition,
            "temperature_avg": temperature_avg,
            "customer_count": customer_count,
            "region": region,
        }
        
        data.append(transaction)
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Sort by date
    df = df.sort_values("transaction_date").reset_index(drop=True)
    
    # Update transaction IDs after sorting
    df["transaction_id"] = [f"T{str(i+1).zfill(6)}" for i in range(len(df))]
    
    return df

if __name__ == "__main__":
    print("Generating sales dataset with 5000 rows...")
    df = generate_sales_data()
    
    # Save to CSV
    output_path = "data/raw/sales_data.csv"
    df.to_csv(output_path, index=False)
    
    print(f"✓ Dataset generated successfully!")
    print(f"✓ Saved to: {output_path}")
    print(f"✓ Total rows: {len(df)}")
    print(f"✓ Date range: {df['transaction_date'].min()} to {df['transaction_date'].max()}")
    print(f"✓ Products: {df['product_id'].nunique()}")
    print(f"✓ Stores: {df['store_id'].nunique()}")
    print("\nFirst few rows:")
    print(df.head())
    print("\nDataset Info:")
    print(df.info())
