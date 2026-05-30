from csv import writer
from datetime import datetime
from pathlib import Path


STOCK_PRICES = {
    "AAPL": 195.50,
    "MSFT": 420.25,
    "GOOGL": 172.80,
    "AMZN": 185.30,
    "TSLA": 175.75,
}


def get_quantity(symbol):
    """Prompt until the user enters a valid non-negative quantity."""
    while True:
        user_input = input(f"Enter quantity for {symbol} (blank for 0): ").strip()

        if user_input == "":
            return 0.0

        try:
            quantity = float(user_input)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if quantity < 0:
            print("Quantity cannot be negative.")
            continue

        return quantity


def calculate_portfolio(stock_prices):
    holdings = []
    total_investment = 0.0

    print("\nAvailable stocks:")
    for symbol, price in stock_prices.items():
        print(f"{symbol}: ${price:.2f}")

    print("\nEnter your share quantities.")
    for symbol, price in stock_prices.items():
        quantity = get_quantity(symbol)
        investment_value = quantity * price
        total_investment += investment_value

        holdings.append(
            {
                "symbol": symbol,
                "price": price,
                "quantity": quantity,
                "investment_value": investment_value,
            }
        )

    return holdings, total_investment


def format_currency(amount):
    return f"${amount:.2f}"


def display_results(holdings, total_investment):
    print("\nPortfolio Summary")
    print("-" * 60)
    print(f"{'Stock':<10}{'Price':>14}{'Quantity':>14}{'Value':>16}")
    print("-" * 60)

    for holding in holdings:
        print(
            f"{holding['symbol']:<10}"
            f"{format_currency(holding['price']):>14}"
            f"{holding['quantity']:>14.2f}"
            f"{format_currency(holding['investment_value']):>16}"
        )

    print("-" * 60)
    print(f"Total Investment Value: {format_currency(total_investment)}")


def get_save_choice():
    while True:
        choice = input("\nSave result? (y/n): ").strip().lower()

        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no", ""):
            return False

        print("Please enter y or n.")


def get_file_format():
    while True:
        file_format = input("Choose file format (txt/csv): ").strip().lower()

        if file_format in ("txt", "csv"):
            return file_format

        print("Please enter txt or csv.")


def save_as_txt(file_path, holdings, total_investment):
    with file_path.open("w", encoding="utf-8") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("-" * 60 + "\n")
        file.write(f"{'Stock':<10}{'Price':>14}{'Quantity':>14}{'Value':>16}\n")
        file.write("-" * 60 + "\n")

        for holding in holdings:
            file.write(
                f"{holding['symbol']:<10}"
                f"{format_currency(holding['price']):>14}"
                f"{holding['quantity']:>14.2f}"
                f"{format_currency(holding['investment_value']):>16}\n"
            )

        file.write("-" * 60 + "\n")
        file.write(f"Total Investment Value: {format_currency(total_investment)}\n")


def save_as_csv(file_path, holdings, total_investment):
    with file_path.open("w", newline="", encoding="utf-8") as file:
        csv_writer = writer(file)
        csv_writer.writerow(["Stock", "Price", "Quantity", "Investment Value"])

        for holding in holdings:
            csv_writer.writerow(
                [
                    holding["symbol"],
                    f"{holding['price']:.2f}",
                    f"{holding['quantity']:.2f}",
                    f"{holding['investment_value']:.2f}",
                ]
            )

        csv_writer.writerow([])
        csv_writer.writerow(["Total Investment Value", "", "", f"{total_investment:.2f}"])


def save_results(holdings, total_investment):
    output_dir = Path(__file__).parent / "outputs"
    output_dir.mkdir(exist_ok=True)

    file_format = get_file_format()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = output_dir / f"portfolio_result_{timestamp}.{file_format}"

    if file_format == "txt":
        save_as_txt(file_path, holdings, total_investment)
    else:
        save_as_csv(file_path, holdings, total_investment)

    print(f"Result saved to: {file_path}")


def main():
    print("Stock Portfolio Tracker")
    print("=" * 60)

    holdings, total_investment = calculate_portfolio(STOCK_PRICES)
    display_results(holdings, total_investment)

    if get_save_choice():
        save_results(holdings, total_investment)
    else:
        print("Result was not saved.")


if __name__ == "__main__":
    main()
