# Stock Price Visualizer

A Python script that downloads one month of stock data with yfinance, plots the closing price and saves the chart as an image.

## Features
- Accepts a stock symbol from the user
- Plots closing prices for the last month
- Saves the chart as `stock.png` in the project folder

## Technologies
Python, yfinance, Matplotlib

## How to Run
Open a terminal in this project folder, then run:

```bash
pip install yfinance matplotlib
python main.py
```

Enter a symbol such as `AAPL`. For shares on India's NSE, add `.NS`, for example `TCS.NS`.

## Limitations
- Shows a fixed one-month period
- Does not check for invalid symbols
- Depends on Yahoo Finance data

## Future Improvements
- Choose the date range
- Add moving averages
- Compare several stocks

## Author
**Arsheen Shaikh**
