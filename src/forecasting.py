import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error
import pickle
import os

def load_and_preprocess_data(filepath):
    """Loads dataset and performs feature engineering for time series."""
    df = pd.read_csv(filepath)
    df['Date'] = pd.to_datetime(df['Date'])
    
    # Feature Engineering based on date
    df['DayOfWeek'] = df['Date'].dt.dayofweek
    df['Month'] = df['Date'].dt.month
    df['IsWeekend'] = df['DayOfWeek'].apply(lambda x: 1 if x >= 5 else 0)
    
    # Create Lag features (Demand of previous week)
    df = df.sort_values(by=['Category', 'Date'])
    df['Sales_Lag_7'] = df.groupby('Category')['Sales_Quantity'].shift(7)
    df['Sales_Lag_14'] = df.groupby('Category')['Sales_Quantity'].shift(14)
    
    # Drop NaNs created by lag features
    df = df.dropna()
    return df

def train_forecasting_model():
    """Trains an XGBoost Model to forecast sales."""
    print("Training Forecasting Model...")
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'retail_sales.csv')
    df = load_and_preprocess_data(data_path)
    
    # One-Hot Encoding for Categories
    df_encoded = pd.get_dummies(df, columns=['Category'], drop_first=False)
    
    # Sort chronologically before splitting to avoid category bias
    df_encoded = df_encoded.sort_values('Date')
    df = df.loc[df_encoded.index]
    
    # Define Input Features (X) and Target (y)
    features = [col for col in df_encoded.columns if col not in ['Date', 'Sales_Quantity']]
    X = df_encoded[features]
    y = df_encoded['Sales_Quantity']
    
    # Train-test split (Sequential splitting since it's time series)
    split_index = int(len(df) * 0.8)
    X_train, X_test = X.iloc[:split_index], X.iloc[split_index:]
    y_train, y_test = y.iloc[:split_index], y.iloc[split_index:]
    
    # XGBoost Regressor
    model = xgb.XGBRegressor(n_estimators=100, learning_rate=0.1, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate
    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    
    print(f"Model Evaluation -> MAE: {mae:.2f}, RMSE: {rmse:.2f}")
    
    # Save Model
    model_dir = os.path.join(os.path.dirname(__file__), '..', 'models')
    with open(os.path.join(model_dir, 'xgboost_forecast_model.pkl'), 'wb') as f:
        pickle.dump(model, f)
        
    # Save predictions dataframe for Visualization & Inventory
    test_results = df.iloc[split_index:].copy()
    test_results['Predicted_Sales'] = predictions.round()
    test_results.to_csv(os.path.join(os.path.dirname(__file__), '..', 'data', 'predictions.csv'), index=False)
    print("Predictions saved and Model Serialized successfully.")

if __name__ == "__main__":
    train_forecasting_model()
