
import csv
from datetime import datetime

portfolio = {}


def add_stock():
    print("\n--- ADD STOCK ---")

    ticker = input("Enter stock ticker: ").strip().upper()

    if not ticker.isalnum():
        print("Invalid ticker symbol!")
        return

    try:
        buy_price = float(input("Enter buying price: "))
        quantity = int(input("Enter quantity: "))
        current_price = float(input("Enter current market price: "))

        if buy_price <= 0 or current_price <= 0 or quantity <= 0:
            print("Values must be greater than zero!")
            return

    except ValueError:
        print("Please enter valid numerical values!")
        return

    # Store stock details in dictionary
    if ticker in portfolio:
        old = portfolio[ticker]

        total_quantity = old["quantity"] + quantity

        total_investment = (
            old["buy_price"] * old["quantity"]
            + buy_price * quantity
        )

        portfolio[ticker] = {
            "buy_price": total_investment / total_quantity,
            "quantity": total_quantity,
            "current_price": current_price
        }

    else:
        portfolio[ticker] = {
            "buy_price": buy_price,
            "quantity": quantity,
            "current_price": current_price
        }

    print(f"{ticker} added successfully!")


def view_portfolio():

    if not portfolio:
        print("\nPortfolio is empty!")
        return

    total_invested = 0
    total_market_value = 0

    print("\n========== PORTFOLIO SUMMARY ==========")

    print(
        f"{'STOCK':<10}{'QTY':<8}"
        f"{'INVESTED':<14}{'MARKET VALUE':<16}"
        f"{'GAIN/LOSS':<14}{'GAIN %'}"
    )

    print("-" * 80)

    for ticker, details in portfolio.items():

        buy_price = details["buy_price"]
        quantity = details["quantity"]
        current_price = details["current_price"]

        invested = buy_price * quantity
        market_value = current_price * quantity

        gain_loss = market_value - invested
        percentage = (gain_loss / invested) * 100

        total_invested += invested
        total_market_value += market_value

        print(
            f"{ticker:<10}{quantity:<8}"
            f"{invested:<14.2f}"
            f"{market_value:<16.2f}"
            f"{gain_loss:<14.2f}"
            f"{percentage:.2f}%"
        )

    overall_gain = total_market_value - total_invested
    overall_percentage = (overall_gain / total_invested) * 100

    print("-" * 80)
    print(f"Total Investment : Rs. {total_invested:.2f}")
    print(f"Market Value     : Rs. {total_market_value:.2f}")
    print(f"Total Gain/Loss  : Rs. {overall_gain:.2f}")
    print(f"Overall Return   : {overall_percentage:.2f}%")


def save_to_csv():

    if not portfolio:
        print("\nNo data available to save!")
        return

    filename = "portfolio_summary.csv"

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Date",
            "Ticker",
            "Quantity",
            "Buy Price",
            "Current Price",
            "Invested Amount",
            "Market Value",
            "Gain/Loss",
            "Gain Percentage"
        ])

        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        for ticker, details in portfolio.items():

            buy_price = details["buy_price"]
            quantity = details["quantity"]
            current_price = details["current_price"]

            invested = buy_price * quantity
            market_value = current_price * quantity

            gain_loss = market_value - invested
            percentage = (gain_loss / invested) * 100

            writer.writerow([
                date,
                ticker,
                quantity,
                buy_price,
                current_price,
                invested,
                market_value,
                gain_loss,
                percentage
            ])

    print(f"\nPortfolio saved successfully to {filename}!")


def main():

    while True:

        print("\n========== INVESTMENT PORTFOLIO TRACKER ==========")
        print("1. Add Stock")
        print("2. View Portfolio")
        print("3. Save Portfolio to CSV")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_stock()

        elif choice == "2":
            view_portfolio()

        elif choice == "3":
            save_to_csv()

        elif choice == "4":
            print("\nThank you for using Portfolio Tracker!")
            break

        else:
            print("\nInvalid choice! Try again.")


if __name__ == "__main__":
    main()
