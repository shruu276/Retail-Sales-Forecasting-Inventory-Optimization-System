import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# Streamlit App Configuration
st.set_page_config(page_title="Retail System Dashboard", layout="wide")

st.title("🛒 Retail Sales Forecasting & Inventory Optimization System")
st.markdown("This dashboard provides an AI-powered look at retail demand and proactive inventory management.")

# Dynamic paths
data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
pred_path = os.path.join(data_dir, 'predictions.csv')
inv_path = os.path.join(data_dir, 'inventory_recommendations.csv')

try:
    # Load data
    preds = pd.read_csv(pred_path)
    preds['Date'] = pd.to_datetime(preds['Date'])
    inv_df = pd.read_csv(inv_path)
    
    # Section 1: Forecasting View
    st.header("📈 Sales Forecasting (Actual vs Predicted)")
    
    category = st.selectbox("Select Product Category", preds['Category'].unique())
    cat_preds = preds[preds['Category'] == category].tail(30) # Show last 30 days
    
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(cat_preds['Date'], cat_preds['Sales_Quantity'], label='Actual Sales', marker='o', color='blue')
    ax.plot(cat_preds['Date'], cat_preds['Predicted_Sales'], label='Forecasted Sales', linestyle='--', color='orange')
    ax.set_title(f"{category} - Last 30 Days Forecast vs Actual")
    ax.set_xlabel("Date")
    ax.set_ylabel("Sales Volume")
    ax.legend()
    st.pyplot(fig)
    
    # Section 2: Inventory Optimization
    st.header("📦 Inventory Optimization & Replenishment Logic")
    st.markdown("Below are calculations based on the standard Continuous Review System.")
    
    # Color coding "Action Needed" column
    def color_action(val):
        color = 'red' if val == 'YES' else 'green'
        return f'color: {color}; font-weight: bold'
        
    styled_inv = inv_df.style.map(color_action, subset=['Action Needed'])
    st.dataframe(styled_inv, use_container_width=True)
    
    # Section 3: Alerts
    st.subheader("⚠️ Stock Alerts")
    for index, row in inv_df.iterrows():
        if row['Action Needed'] == 'YES':
            st.error(f"ALERT: {row['Category']} stock is BELOW Reorder Point! Consider ordering {row['Reorder Point'] + row['Safety Stock']} units.")
        else:
            st.success(f"OK: {row['Category']} is sufficiently stocked.")

except FileNotFoundError:
    st.error("Data files not found! Please run `data_generator.py`, `forecasting.py`, and `inventory.py` first to generate simulations and models.")
except Exception as e:
    st.error(f"An unexpected error occurred: {e}")
