import matplotlib.pyplot as plt
import pandas as pd

def generate_performance_chart(df_results):
    """Draws a professional, clean visual comparing the strategy vs the market."""
    plt.figure(figsize=(12, 6))
    
    # Calculate cumulative growth of $1 over time for both paths
    market_cumulative = (1 + df_results['returns'].dropna()).cumprod() * 100 - 100
    strategy_cumulative = (1 + df_results['strategy_returns_after_fees'].dropna()).cumprod() * 100 - 100
    
    # Plot lines
    plt.plot(market_cumulative, label='Market Buy & Hold (BTC)', color='#F7931A', linewidth=2)
    plt.plot(strategy_cumulative, label='Our ML Strategy (After Fees)', color='#10B981', linewidth=2)
    
    # Chart Styling
    plt.title('Equity Curve: ML Quantitative Trading Strategy vs Market', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Trading Windows (Hours)', fontsize=12)
    plt.ylabel('Cumulative Return (%)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend(fontsize=11, loc='upper left')
    
    # Show the chart instantly in Google Colab
    plt.tight_layout()
    plt.show()
