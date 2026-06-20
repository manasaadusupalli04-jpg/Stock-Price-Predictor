import pandas as pd

def create_features(data):
    df = data.copy()
    
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
        
    if 'Close' in df.columns:
        final_df = df[['Close']].copy()
    elif 'Adj Close' in df.columns:
        final_df = df[['Adj Close']].copy()
        final_df.columns = ['Close']
    else:
        col = [c for c in df.columns if 'close' in str(c).lower()][0]
        final_df = df[[col]].copy()
        final_df.columns = ['Close']

    final_df['Close'] = pd.to_numeric(final_df['Close'], errors='coerce')
    
    final_df['Close_Lag1'] = final_df['Close'].shift(1)
    final_df['MA5'] = final_df['Close'].shift(1).rolling(window=5).mean()
    final_df['MA20'] = final_df['Close'].shift(1).rolling(window=20).mean()
    
    final_df.dropna(inplace=True)
    
    return final_df