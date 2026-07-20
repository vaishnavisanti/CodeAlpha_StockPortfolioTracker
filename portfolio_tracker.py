# Predefined stock prices
prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140
}

# Total investment value
total = 0

# Ask user for number of stocks
n = int(input("How many stocks do you own? "))

for _ in range(n):
    stock = input("Enter stock name: ").upper()
    qty = int(input("Enter quantity: "))

    if stock in prices:
        value = prices[stock] * qty
        total += value
        print(f"{stock} value: ${value}")
    else:
        print("Stock not found in price list.")

# Display total investment
print("\nTotal investment value: $", total)

# Optional: save result to file
with open("portfolio.txt", "w") as file:
    file.write(f"Total investment value: ${total}")
    