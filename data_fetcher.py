import yfinance as yf
from datetime import datetime, timedelta
import pandas as pd
from config import STOCKS, TRADING_DAYS

def fetch_stock_data():
    end = datetime.today()
    start = end - timedelta(days=TRADING_DAYS)
    data = {}

    for stock in STOCKS:
        try:
            print(f"Fetching data for {stock}")
            df = yf.download(stock, start=start.strftime('%Y-%m-%d'), interval="1d", auto_adjust=False)

            if df.empty:
                print(f"No data for {stock}. Skipping.")
                continue

            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)

            if "Close" not in df.columns or "Volume" not in df.columns:
                print(f"Missing columns in data for {stock}. Skipping.")
                continue

            df = df[["Close", "Volume"]]
            df.dropna(inplace=True)
            data[stock] = df

        except Exception as e:
            print(f"Error fetching {stock}: {e}")
            continue

    return data





