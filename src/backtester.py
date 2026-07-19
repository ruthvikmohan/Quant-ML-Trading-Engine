import numpy as np
import matplotlib.pyplot as plt

def run_backtest(df_test, predictions):
    """Simulates execution and draws a professional performance comparison chart."""
    df_test = df_test.copy()
    df_test['pred_position'] = np.where(predictions == 1, 1, -1)
    
    # Calculate raw strategy returns
    df_test['strategy_returns'] = df_test['pred_position'] * df_test['returns'].shift(-1)
    
    # Apply 0.1% transaction fee whenever the position changes direction
    df_test['position_changes'] = df_test['pred_position'].diff().abs()
    df_test['fees'] = np.where(df_test['position_changes'] > 0, 0.001, 0.0)
    df_test['strategy_returns_after_fees'] = df_test['strategy_returns'] - df_test['fees']
    
    # Calculate cumulative returns over time for plotting
    df_test['cum_market_returns'] = (1 + df_test['returns'].dropna()).cumprod() - 1
    df_test['cum_strategy_returns'] = (1 + df_test['strategy_returns_after_fees'].dropna()).cumprod() - 1
    
    # Final values for text output
    cum_market = df_test['cum_market_returns'].iloc[-1]
    cum_strat = df_test['cum_strategy_returns'].iloc[-1]
    
    # Annualized Sharpe Ratio calculation
    sharpe = (df_test['strategy_returns_after_fees'].mean() / df_test['strategy_returns_after_fees'].std()) * np.sqrt(365 * 24)
    
    print(f"📊 Market Buy & Hold Return: {cum_market*100:.2f}%")
    print(f"🤖 ML Strategy Return (After Fees): {cum_strat*100:.2f}%")
    print(f"🏆 Annualized Sharpe Ratio: {sharpe:.2f}")
    
    # --- CHART GENERATION ENGINE ---
    plt.figure(figsize=(12, 6))
    plt.plot(df_test['timestamp'], df_test['cum_market_returns'] * 100, label='Market (BTC Buy & Hold)', color='orange', lw=2)
    plt.plot(df_test['timestamp'], df_test['cum_strategy_returns'] * 100, label='ML Strategy (After Fees)', color='blue', lw=2)
    
    plt.title('Quantitative Engine: Model Strategy vs Market Baseline', fontsize=14, fontweight='bold')
    plt.xlabel('Timeline', fontsize=12)
    plt.ylabel('Cumulative Return (%)', fontsize=12)
    plt.legend(fontsize=11)
    plt.grid(True, linestyle='--', alpha=0.5)
    
    # Save chart image to the data folder
    plt.savefig('data/performance_chart.png', bbox_inches='tight', dpi=150)
    plt.close()
    
    return df_test
