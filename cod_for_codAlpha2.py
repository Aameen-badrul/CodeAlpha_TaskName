stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 300,
    "AMZN": 135
}

total_investment = 0

print("Available stocks and prices:")
for stock, price in stock_prices.items():
    print(stock, ":", price)

while True:
    stock_name = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock_name == "DONE":
        break
    if stock_name not in stock_prices:
        print(" Stock not found. Try again.")
        continue

    quantity = int(input("Enter quantity of " + stock_name + ": "))
    investment = stock_prices[stock_name] * quantity
    total_investment += investment
    print("Added", quantity, "shares of", stock_name, "worth", investment)

print("\n Total Investment Value =", total_investment)
