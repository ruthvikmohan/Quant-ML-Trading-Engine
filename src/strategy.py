from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

def train_trading_model(df):
    """Trains a Random Forest using structural momentum inputs."""
    # Updated to include professional quantitative features
    feature_cols = ['macd_signal', 'rsi', 'volatility', 'returns']
    X = df[feature_cols]
    y = df['target']
    
    # Chronological split to prevent lookahead bias
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)
    
    # min_samples_leaf=5 stops the model from over-fitting and trading erratically
    model = RandomForestClassifier(n_estimators=100, min_samples_leaf=5, random_state=42)
    model.fit(X_train, y_train)
    
    predictions = model.predict(X_test)
    return model, X_test, y_test, predictions
