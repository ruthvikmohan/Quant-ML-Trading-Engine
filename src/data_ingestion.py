import ccxt
import pandas as pd

def fetch_historical_data(symbol="BTC/USDT", timeframe="1h", limit=1000):
    """Fetches historical candlestick data safely from Kraken to avoid Colab IP blocks."""
    # Switching to kraken bypasses the regional restrictions on Google's cloud servers
    exchange = ccxt.kraken({'enableRateLimit': True})
    ohlcv = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
    df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    return df

