import pandas as pd
import ta

def apply_strategy(df):
    df = df.copy()


    df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
    if df["Close"].ndim > 1:
        df["Close"] = df["Close"].squeeze()


    df.dropna(subset=["Close"], inplace=True)

    
    try:
        rsi = ta.momentum.RSIIndicator(close=df["Close"], window=14)
        df["RSI"] = rsi.rsi()
    except Exception as e:
        df["RSI"] = 0
        print(f"Warning: Failed to calculate RSI → {e}")


    df["20DMA"] = df["Close"].rolling(window=20).mean()
    df["50DMA"] = df["Close"].rolling(window=50).mean()

    
    df["Buy"] = ((df["RSI"] < 45) & (df["20DMA"] > df["50DMA"])).astype(int)
    df["Sell"] = ((df["RSI"] > 55) & (df["20DMA"] < df["50DMA"])).astype(int)

    
    df.dropna(subset=["RSI", "20DMA", "50DMA"], inplace=True)

    return df






















