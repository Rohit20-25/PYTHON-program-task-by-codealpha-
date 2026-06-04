# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

# Number of different stocks
n = int(input("Enter the number of stocks you want to add: "))

# Input stock details
for i in range(n):
    stock_name = input("\nEnter stock name (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        portfolio[stock_name] = quantity
    else:
        print("Stock not found! Skipping...")

# Calculate total investment
print("\n----- Portfolio Summary -----")
for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_investment += value
    print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}")

print("\nTotal Investment Value = $", total_investment)

# Save result to a text file
with open("portfolio.txt", "w") as file:
    file.write("Portfolio Summary\n")
    file.write("-----------------\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}\n")

    file.write(f"\nTotal Investment Value = ${total_investment}")

print("\nPortfolio details saved in 'portfolio.txt'")