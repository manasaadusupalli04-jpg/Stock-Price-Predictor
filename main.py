from src.data_loader import download_stock_data
from src.features import create_features
from src.model import train_and_evaluate

def main():
    ticker = "AAPL"
    start_date = "2020-01-01"
    end_date = "2026-01-01"
    
    raw_data = download_stock_data(ticker, start_date, end_date)
    processed_data = create_features(raw_data)
    train_and_evaluate(processed_data, ticker)

if __name__ == "__main__":
    main()