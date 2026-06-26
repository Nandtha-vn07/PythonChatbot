# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 175
}

portfolio = {}
total_investment = 0

print("=" * 50)
print("📈 Welcome to Stock Portfolio Tracker")
print("=" * 50)
print("Available Stocks:")

for stock, price in stock_prices.items():
    print(f"{stock} : Rs{price}")

print("\nEnter 'done' when you finish adding stocks.\n")

# Take user input
while True:
    stock_name = input("Enter Stock Symbol: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Stock not found. Please choose from the available stocks.\n")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock_name}: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.\n")
            continue

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    except ValueError:
        print("❌ Please enter a valid number.\n")

print("\n" + "=" * 50)
print("          PORTFOLIO SUMMARY")
print("=" * 50)

if len(portfolio) == 0:
    print("No stocks were added.")
else:
    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        total_investment += investment

        print(f"{stock}")
        print(f"   Price    : Rs{stock_prices[stock]}")
        print(f"   Quantity : {quantity}")
        print(f"   Value    : Rs{investment}\n")

    print("-" * 50)
    print(f"Total Investment Value: Rs{total_investment}")
    print("-" * 50)

    # Save to a text file
    with open("portfolio_summary.txt", "w") as file:
        file.write("STOCK PORTFOLIO SUMMARY\n")
        file.write("=" * 40 + "\n")

        for stock, quantity in portfolio.items():
            investment = stock_prices[stock] * quantity
            file.write(
                f"{stock} - Price: Rs{stock_prices[stock]}, "
                f"Quantity: {quantity}, "
                f"Value: Rs{investment}\n"
            )

        file.write("=" * 40 + "\n")
        file.write(f"Total Investment: Rs{total_investment}")

    print("\n✅ Portfolio summary saved as 'portfolio_summary.txt'")