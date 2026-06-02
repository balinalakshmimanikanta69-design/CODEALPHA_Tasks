# Stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 140,
    "AMZN": 160
}

total_investment = 0

print("📈 Stock Portfolio Tracker")

while True:

    stock_name = input("Enter stock name (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        stock_value = stock_prices[stock_name] * quantity

        total_investment += stock_value

        print(f"{stock_name} value = ${stock_value}")

    else:
        print("Stock not available.")

print("\n💰 Total Investment Value =", total_investment)

# Save result into file
file = open("portfolio.txt", "w")

file.write(f"Total Investment Value = ${total_investment}")

file.close()

print("Portfolio saved successfully!")