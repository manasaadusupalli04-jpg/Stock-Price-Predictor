import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

def train_and_evaluate(df, ticker):
    X = df[['Close_Lag1', 'MA5', 'MA20']]
    y = df['Close']
    split = int(len(df) * 0.8)
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    predictions = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    print(f"\n--- Model Results for {ticker} ---")
    print(f"Root Mean Squared Error (RMSE): ${rmse:.2f}\n")
    
    plt.figure(figsize=(10, 5))
    plt.plot(y_test.index, y_test.values, label="Actual Price", color="blue")
    plt.plot(y_test.index, predictions, label="Predicted Price", color="red", linestyle="--")
    plt.title(f"{ticker} Stock Price Prediction")
    plt.legend()
    plt.savefig(f"data/{ticker}_prediction_plot.png")
    print(f"Plot saved to data/{ticker}_prediction_plot.png")
    plt.show()