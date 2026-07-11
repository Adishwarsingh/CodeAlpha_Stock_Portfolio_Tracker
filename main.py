# --------------------------------------------
# CodeAlpha Task 2 - Stock Portfolio Tracker
# Developed by: Adishwar Singh
# --------------------------------------------

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 130
}

# User Portfolio
portfolio = {}


def display_stocks():
    print("\nAvailable Stocks")
    print("-" * 35)
    for stock, price in stock_prices.items():
        print(f"{stock} : ${price}")


def add_stock():
    display_stocks()

    stock = input("\nEnter Stock Name: ").upper()

    if stock not in stock_prices:
        print("❌ Invalid Stock Name!")
        return

    try:
        quantity = int(input("Enter Quantity: "))

        if quantity <= 0:
            print("❌ Quantity must be greater than 0.")
            return

    except ValueError:
        print("❌ Please enter a valid number.")
        return

    portfolio[stock] = portfolio.get(stock, 0) + quantity
    print("✅ Stock Added Successfully!")


def view_portfolio():

    if not portfolio:
        print("\n⚠️ Portfolio is Empty!")
        return

    print("\nYour Portfolio")
    print("-" * 50)

    total = 0

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = price * quantity
        total += investment

        print(
            f"{stock} | Quantity: {quantity} | Price: ${price} | Total: ${investment}"
        )

    print("-" * 50)
    print(f"Total Investment = ${total}")


def save_report():

    total = 0

    with open("investment_report.txt", "w") as file:

        file.write("STOCK PORTFOLIO REPORT\n")
        file.write("=" * 40 + "\n\n")

        if not portfolio:

            file.write("Portfolio is Empty.\n")

        else:

            for stock, quantity in portfolio.items():

                price = stock_prices[stock]
                investment = price * quantity
                total += investment

                file.write(
                    f"{stock} | Quantity: {quantity} | Price: ${price} | Total: ${investment}\n"
                )

            file.write("\n")
            file.write("=" * 40 + "\n")
            file.write(f"Total Investment = ${total}")

    print("✅ Report Saved Successfully as investment_report.txt")


while True:

    print("\n")
    print("=" * 45)
    print("      STOCK PORTFOLIO TRACKER")
    print("=" * 45)

    print("1. Display Available Stocks")
    print("2. Add Stock")
    print("3. View Portfolio")
    print("4. Save Report")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        display_stocks()

    elif choice == "2":
        add_stock()

    elif choice == "3":
        view_portfolio()

    elif choice == "4":
        save_report()

    elif choice == "5":
        print("\n👋 Thank you for using Stock Portfolio Tracker.")
        break

    else:
        print("❌ Invalid Choice! Please Try Again.")