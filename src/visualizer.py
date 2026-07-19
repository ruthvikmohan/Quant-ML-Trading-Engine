import matplotlib.pyplot as plt
import pandas as pd

def generate_performance_chart(df_results):
    """Generates a professional equity curve visualization for the repository."""
    plt.figure(figsize=(12, 6))
    
    # Calculate cumulative returns over the test period
    market_cumulative = (1 + df_results['returns'].dropna()).cumprod() - 1
    strategy_cumulative = (1 + df_results['strategy_returns_after_fees'].dropna()).cumprod() - 1
    
    # Plot curves
    plt.plot(df_results['timestamp'].iloc[1:], market_cumulative * 100, label='Market (BTC/USDT Buy & Hold)', color='grey', alpha=0.7)
    plt.plot(df_results['timestamp'].iloc[1:], strategy_cumulative * 100, label='ML Engine Strategy (After Fees)', color='blue', linewidth=2)
    
    # Styling for institutional look
    plt.title('Equity Curve Comparison: ML Strategy vs Market Baseline', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Date & Time', fontsize=12)
    plt.ylabel('Cumulative Return (%)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend(fontsize=11, loc='upper left')
    
    # Save the file to disk for GitHub upload
    plt.savefig('performance_chart.png', dpi=300, bbox_inches='tight')
    print("📈 Performance chart saved successfully as 'performance_chart.png'!")
