import pandas as pd

def create_features(data):
    if isinstance(data.columns, pd.MultiIndex):
        df = data['Close'].copy()
    else:
        col = 'Close' if 'Close' in data.columns else 'Adj Close'
        df = data[[col]].copy()
        
    df.columns = ['Close']
    
    df['Close_Lag1'] = df['Close'].shift(1)
    df['MA5'] = df['Close'].shift(1).rolling(window=5).mean()
    df['MA20'] = df['Close'].shift(1).rolling(window=20).mean()
    
    df.dropna(inplace=True)
    return df