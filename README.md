# Stock Portfolio Tracker

A simple Python command-line stock portfolio tracker that calculates total investment value using manually defined stock prices.

## Concepts Used

- Dictionary
- Input and output
- Basic arithmetic
- File handling

## Features

- Uses a stock price dictionary for `AAPL`, `MSFT`, `GOOGL`, `AMZN`, and `TSLA`
- Asks the user to enter share quantities
- Calculates each stock's investment value
- Displays the total investment value
- Optionally saves the result as `.txt` or `.csv`

## How to Run

Open a terminal in this folder and run:

```bash
python portfolio_tracker.py
```

## Notes

The stock prices are manually defined demo values inside `portfolio_tracker.py`. You can edit the `STOCK_PRICES` dictionary to use different symbols or prices.

Saved files are created in the `outputs` folder with timestamped names.
