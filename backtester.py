def backtest(df):
    trades = []
    position = None

    for i in range(len(df)):
        close_price = float(df["Close"].iloc[i]) 


        if df["Buy"].iloc[i] == 1 and position is None:
            position = close_price

    
        elif df["Sell"].iloc[i] == 1 and position is not None:
            profit = close_price - position
            trades.append(profit)
            position = None


    if position is not None:
        final_price = float(df["Close"].iloc[-1])
        profit = final_price - position
        trades.append(profit)
        

    return trades








