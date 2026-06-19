import yfinance as yf
import os

def download_stock_data(ticker, start_date, end_date):
    print(f"Downloading data for {ticker}...")
    data = yf.download(ticker, start=start_date, end=end_date)
    os.makedirs('data', exist_ok=True)
    data.to_csv(f"data/{ticker}_raw.csv")
    return data