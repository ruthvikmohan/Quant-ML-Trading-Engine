# Quantitative Crypto Backtesting & ML Strategy Engine

An enterprise-grade, end-to-end Machine Learning pipeline and modular simulation framework designed to evaluate structural alpha in cryptocurrency markets. The system ingests high-frequency market candles, engineers non-linear mathematical features, trains an ensemble forecasting model, and executes a rigorous time-series backtest penalized by realistic execution frictions.

---

## 🏗️ System Architecture

```text
       [ Public Exchange API (Kraken) ]
                     │
                     ▼
         src/data_ingestion.py ──► (Saves RAW OHLCV DataFrame)
                     │
                     ▼
           src/features.py     ──► (Calculates RSI, MACD, & Volatility)
                     │
                     ▼
           src/strategy.py     ──► (Trains Time-Series Random Forest)
                     │
                     ▼
          src/backtester.py    ──► [ Applies 0.1% Taker Fees ]
                     │
                     ▼
       [ Performance Visualization & Metrics ]
```

---

## 🧮 Mathematical Formulation

### 1. Relative Strength Index (RSI)
To capture localized overbought/oversold momentum structural states over a lookback window n = 14:

\[\Delta P_t = P_t - P_{t-1}\]

\[RS = rac{	ext{EMA}_n(\max(\Delta P_t, 0))}{	ext{EMA}_n(-\min(\Delta P_t, 0))}\]

\[	ext{RSI} = 100 - \left( rac{100}{1 + RS} ight)\]

### 2. Moving Average Convergence Divergence (MACD)
To isolate mathematical trend acceleration and dynamic trend crossovers:

\[	ext{MACD Line} = 	ext{EMA}_{12}(P_t) - 	ext{EMA}_{26}(P_t)\]

\[	ext{Signal Line} = 	ext{EMA}_{9}(	ext{MACD Line})\]

\[\mathbf{X}_{	ext{MACD}} = egin{cases} 1 & 	ext{if } 	ext{MACD Line} > 	ext{Signal Line} \\ -1 & 	ext{otherwise} \end{cases}\]

### 3. Institutional Frictions & Performance Calibration
Real-world trading strategies are heavily penalized by trading fees (C = 0.1%). Positions are mapped to \(S_t \in \{-1, 1\}\) (Short / Long). Strategy returns after fees are formulated as:

\[R_{	ext{raw}, t} = S_t \cdot \left( rac{P_{t+1} - P_t}{P_t} ight)\]

\[	ext{Fee}_t = egin{cases} 0.001 & 	ext{if } S_t 
eq S_{t-1} \\ 0 & 	ext{otherwise} \end{cases}\]

\[R_{	ext{strategy}, t} = R_{	ext{raw}, t} - 	ext{Fee}_t\]

The **Annualized Sharpe Ratio** is calculated over hourly resolution data (N = 365 × 24):

\[	ext{Sharpe} = rac{\mathbb{E}[R_{	ext{strategy}}]} {\sigma(R_{	ext{strategy}})} 	imes \sqrt{N}\]

---

## 📈 Performance Log

Our baseline structural model was evaluated over **721 hours of historical BTC/USDT data**:

| Metric | System Output |
| :--- | :--- |
| **Market Buy & Hold Return** | `+3.63%` |
| **ML Strategy Return (After Fees)** | `-4.36%` |
| **Annualized Sharpe Ratio** | `-9.54` |

### Post-Mortem Assessment for Institutional Reviewers
The underperformance highlights structural market efficiencies and the aggressive impact of execution churn. Because the raw classification configuration updates positioning rapidly, transaction slippage and taker fees (0.1%) compound into alpha drag. This baseline explicitly proves that execution costs must dictate modeling constraints—preventing the lookahead and zero-friction fallacies common in unpenalized theoretical backtesters.

---

## 🚀 Execution & Setup

### Dependencies
Ensure your local environment matches the workspace requirements:
```text
ccxt>=4.2.0
pandas>=2.0.0
numpy>=1.24.0
scikit-learn>=1.2.0
matplotlib>=3.7.0
```

### Run Pipeline
Execute the master framework handler to pull data, process metrics, train models, and save outputs:
```bash
python main.py
```
