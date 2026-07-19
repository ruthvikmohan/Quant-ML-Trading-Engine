import numpy as np
import pandas as pd

def generate_features(df):
    """Calculates professional momentum and strength metrics to reduce over-trading."""
    df = df.copy()
    
    # 1. Percent returns
    df['returns'] = df['close'].pct_change()
    
    # 2. RSI (Relative Strength Index - 14 periods)
    delta = df['close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / (loss + 1e-9)
    df['rsi'] = 100 - (100 / (1 + rs))
    
    # 3. MACD Signal (Moving Average Convergence Divergence)
    exp1 = df['close'].ewm(span=12, adjust=False).mean()
    exp2 = df['close'].ewm(span=26, adjust=False).mean()
    df['macd'] = exp1 - exp2
    df['macd_signal_line'] = df['macd'].ewm(span=9, adjust=False).mean()
    df['macd_signal'] = np.where(df['macd'] > df['macd_signal_line'], 1, -1)
    
    # 4. Volatility Index
    df['volatility'] = df['returns'].rolling(window=20).std()
    
    # Target: 1 if next hour price goes up, 0 if down
    df['target'] = np.where(df['returns'].shift(-1) > 0, 1, 0)
    
    return df.dropna()
