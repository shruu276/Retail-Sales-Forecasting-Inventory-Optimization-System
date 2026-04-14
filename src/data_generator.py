import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_synthetic_data(num_days=365):
    """
    Generates realistic daily synthetic retail sales data for simulation.
    Captures weekend bumps and seasonality.
    """
    print("Generating synthetic retail data...")
    # Set seed for reproducibility
    np.random.seed(42)
    start_date = datetime(2023, 1, 1)
    dates = [start_date + timedelta(days=i) for i in range(num_days)]
    
    # Simulating 3 product categories
    products = ['Electronics', 'Clothing', 'Groceries']
    
    data = []
    
    for date in dates:
        for product in products:
            # Base daily demand
            if product == 'Electronics':
                base_sales = np.random.randint(5, 20)
            elif product == 'Clothing':
                base_sales = np.random.randint(20, 50)
            else: # Groceries
                base_sales = np.random.randint(50, 150)
            
            # Weekend surge (Retail typically sees higher weekend sales)
            if date.weekday() >= 5: # Saturday = 5, Sunday = 6
                base_sales = int(base_sales * 1.4)
                
            # Seasonality / Holiday variations (e.g., Nov-Dec bump)
            if date.month in [11, 12] and product in ['Electronics', 'Clothing']:
                base_sales = int(base_sales * 1.5) # Holiday shopping
                
            data.append({
                'Date': date.strftime('%Y-%m-%d'),
                'Category': product,
                'Sales_Quantity': base_sales,
                'Discount_Applied': np.random.choice([0, 1], p=[0.8, 0.2]) # 20% chance of discount
            })
            
    df = pd.DataFrame(data)
    
    # Save the generated dataset
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'retail_sales.csv')
    df.to_csv(data_path, index=False)
    print(f"Data generated and saved to {data_path}")
    print(df.head())

if __name__ == "__main__":
    generate_synthetic_data()
