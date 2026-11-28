
import csv

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = []
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")
print("\nAvailable Stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Invalid stock name! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        price = stock_prices[stock]
        investment = price * quantity

        portfolio.append([stock, quantity, price, investment])
        total_investment += investment

        print(f"Investment in {stock}: ${investment}")

    except ValueError:
        print("Please enter a valid quantity.")

# Display portfolio
print("\n========== YOUR PORTFOLIO ==========")
print("Stock\tQuantity\tPrice\tInvestment")

for item in portfolio:
    print(f"{item[0]}\t{item[1]}\t\t${item[2]}\t${item[3]}")

print("-----------------------------------")
print(f"Total Investment: ${total_investment}")

# Save results
save = input("\nDo you want to save the portfolio? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Stock", "Quantity", "Price", "Investment"])
        writer.writerows(portfolio)
        writer.writerow(["", "", "Total Investment", total_investment])

    print("Portfolio saved successfully in portfolio.csv")

print("\nThank you for using Stock Portfolio Tracker!")
