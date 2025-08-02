from data_fetcher import fetch_stock_data
from strategy import apply_strategy
from backtester import backtest
from ml_model import train_model
from sheet_logger import get_sheet
from telegram_alerts import send_telegram_alert


def main():
    send_telegram_alert(" Algo Trading Script Started!")
    all_data = fetch_stock_data()
    sheet = get_sheet()

    try:
        trade_tab = sheet.worksheet("TradeLog")
        error_tab = sheet.worksheet("ErrorLog")
    except Exception as e:
        print(f"Google Sheet tab access error: {e}")
        send_telegram_alert(f" Error accessing sheet tabs: {e}")
        return

    for stock, df in all_data.items():
        print(f"\nProcessing {stock}...")

        try:
            df = apply_strategy(df)
            trades = backtest(df)
            acc = train_model(df)

            print(f"\nStock: {stock}")
            print(f"Number of Trades: {len(trades)}")
            print(f"Total Profit: {sum(trades):.2f}")
            print(f"Accuracy: {acc:.2f}")

            
            try:
                summary_tab = sheet.worksheet("Summary")
                summary_tab.append_row([stock, len(trades), round(sum(trades), 2), acc])
            except Exception as e:
                error_tab.append_row([stock, "Sheet Write Error", str(e)])


            for profit in trades:
                trade_tab.append_row([stock, profit])

           
            send_telegram_alert(f"\n{stock} Processed\nTrades: {len(trades)}\nProfit: {sum(trades):.2f}\nAccuracy: {acc:.2f}")

        except Exception as e:
            print(f" Error processing {stock}: {e}")
            error_tab.append_row([stock, "Processing Error", str(e)])
            send_telegram_alert(f" Error processing {stock}: {e}")


if __name__ == "__main__":
    main()
