# Algo-Trading System with ML & Automation

This project is a Python-based prototype for an **Algo-Trading System** that fetches stock data, applies a technical trading strategy (RSI + Moving Averages), logs trades to Google Sheets, sends Telegram alerts, and includes a machine learning model to predict future stock movements.

---

## Features

- Fetches daily stock data from **Yahoo Finance**
- Implements RSI + Moving Average (DMA) crossover strategy
- ML model (Logistic Regression) for signal prediction and accuracy output
- Logs trades, profit/loss, and performance summary to **Google Sheets**
- Sends **Telegram alerts** on Buy/Sell signals and errors
- Auto-execution pipeline through `main.py`

---

## Strategy Logic

1. **Buy Signal** is triggered when:
   - RSI < 30  
   - 20-day DMA > 50-day DMA  

2. **Sell Signal** is triggered when:
   - RSI > 70  
   - 20-day DMA < 50-day DMA  

3. Backtesting Period: **Last 6 Months**

---

## ML Component

- **Model Used**: Logistic Regression
- **Features**: RSI, 20-DMA, 50-DMA
- **Target**: Next-day price direction
- **Output**: Accuracy Score for each stock

---

## Google Sheets Logging

The system logs:
- Trades with Buy/Sell signals and timestamps
- Profit/Loss for each trade
- Summary P&L and win ratio
- Each stock's data in **separate tabs** (or sections)

> Requires Google Service Account JSON credentials

---

## Telegram Alerts

- Sends real-time Buy/Sell alerts
- Error notifications (e.g., data fetch failure)

> Requires a **Telegram Bot Token** and **Chat ID**



