# Stock Portfolio Tracker

# Hardcoded stock prices in USD
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130
}

portfolio = {}

# Get user input for stock holdings
while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not found in price list. Try again.")
        continue
    quantity = int(input(f"Enter number of shares for {stock}: "))
    portfolio[stock] = portfolio.get(stock, 0) + quantity

# Calculate total investment
total_value = 0
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = qty * price
    print(f"{stock}: {qty} shares × ${price} = ${value}")
    total_value += value

print(f"\nTotal portfolio value: ${total_value}")

# Convert USD to INR (Assuming 1 USD = ₹83)
usd_to_inr = 83
total_inr = total_value * usd_to_inr
print(f"Total portfolio value in INR: ₹{total_inr:,}")

# Optional: Save to file
save = input("Save results to file? (y/n): ").lower()
if save == "y":
    # ✅ Use UTF-8 encoding to support ₹ symbol
    with open("portfolio.txt", "w", encoding="utf-8") as f:
        f.write("Stock Portfolio Summary\n")
        f.write("------------------------\n")
        for stock, qty in portfolio.items():
            f.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${qty * stock_prices[stock]}\n")
        f.write(f"\nTotal portfolio value: ${total_value}\n")
        f.write(f"Total portfolio value in INR: ₹{total_inr:,}\n")
    print("✅ Portfolio saved to 'portfolio.txt' successfully (UTF-8 encoded).")
