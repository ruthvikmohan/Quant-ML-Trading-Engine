import os
import pandas as pd
from src.data_ingestion import fetch_historical_data
from src.features import generate_features
from src.strategy import train_trading_model
from src.backtester import run_backtest

def main():
    print("🚀 Starting Live Quantitative Pipeline...")
    
    # --- FIXED: Force create the 'data' folder so the chart can save without crashing ---
    os.makedirs('data', exist_ok=True)
    
    # Fetch data
    raw_data = fetch_historical_data(symbol="BTC/USDT", timeframe="1h", limit=1000)
    print(f"📥 Pulled {len(raw_data)} hours of BTC/USDT data.")
    
    # Engineer features
    feature_df = generate_features(raw_data)
    
    # Train machine learning model
    model, X_test, y_test, predictions = train_trading_model(feature_df)
    
    # Execute backtest and draw chart
    df_test_aligned = feature_df.loc[X_test.index]
    results = run_backtest(df_test_aligned, predictions)
    
    print("✅ Backtest complete and chart saved successfully.")

if __name__ == "__main__":
    main()
