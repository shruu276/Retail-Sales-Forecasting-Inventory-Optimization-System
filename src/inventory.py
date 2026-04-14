import pandas as pd
import numpy as np
import os

def calculate_inventory_metrics():
    """
    Simulates inventory logic to determine when and how much to reorder.
    Using standard inventory calculation formulas:
    - Safety Stock = Z * Std_Dev_Demand * sqrt(Lead_Time)
    - Reorder Point = (Lead_Time * Avg_Daily_Demand) + Safety Stock
    """
    print("Calculating Inventory Optimization Metrics...")
    pred_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'predictions.csv')
    df = pd.read_csv(pred_path)
    
    # Define Supply Chain Constants (Simulated)
    lead_time_days = 5  # Time taken for supplier to deliver
    service_level_z = 1.65  # 95% service level
    
    inventory_summary = []
    
    categories = df['Category'].unique()
    
    for category in categories:
        cat_data = df[df['Category'] == category]
        
        # We rely on predicted sales for inventory planning
        avg_daily_demand = cat_data['Predicted_Sales'].mean()
        std_dev_demand = cat_data['Predicted_Sales'].std()
        
        # Calculations
        safety_stock = service_level_z * std_dev_demand * np.sqrt(lead_time_days)
        reorder_point = (lead_time_days * avg_daily_demand) + safety_stock
        
        # Current synthetic stock status (Random snapshot for dashboard)
        current_stock = np.random.randint(int(avg_daily_demand), int(reorder_point * 1.5))
        reorder_needed = "YES" if current_stock <= reorder_point else "NO"
        
        inventory_summary.append({
            'Category': category,
            'Avg Daily Demand': round(avg_daily_demand, 0),
            'Std Dev Demand': round(std_dev_demand, 1),
            'Safety Stock': round(safety_stock, 0),
            'Reorder Point': round(reorder_point, 0),
            'Simulated Current Stock': current_stock,
            'Action Needed': reorder_needed
        })
        
    inv_df = pd.DataFrame(inventory_summary)
    
    # Save logic output
    inv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'inventory_recommendations.csv')
    inv_df.to_csv(inv_path, index=False)
    
    print("\n--- Inventory Optimization Recommendations ---")
    print(inv_df)
    print(f"\nSaved inventory recommendations to {inv_path}")

if __name__ == "__main__":
    calculate_inventory_metrics()
