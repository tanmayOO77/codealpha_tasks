stock_prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "MSFT": 320, "AMZN": 130}

portfolio = {}

total_investment = 0

print("Welcome to Stock Portfolio Tracker")
print("Available stocks:", stock_prices)

adding_stocks = True

while adding_stocks:
    stock_name = input("Enter stock name (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        adding_stocks = False
        continue

    if stock_name not in stock_prices:
        print("Stock not found in price list. Try again.")
        continue

    quantity = input("Enter quantity: ")

    if not quantity.isdigit():
        print("Please enter a valid number.")
        continue

    quantity = int(quantity)

    price = stock_prices[stock_name]
    cost = price * quantity

    if stock_name in portfolio:
        portfolio[stock_name] = portfolio[stock_name] + quantity
    else:
        portfolio[stock_name] = quantity

    total_investment = total_investment + cost

    print(stock_name, "added:", quantity, "shares at $" + str(price), "= $" + str(cost))

print("\nYour Portfolio Summary")
print("------------------------")

for stock in portfolio:
    qty = portfolio[stock]
    price = stock_prices[stock]
    value = qty * price
    print(stock, "-", qty, "shares -", "$" + str(value))

print("------------------------")
print("Total Investment: $" + str(total_investment))

save_choice = input("\nDo you want to save this to a file? (yes/no): ").lower()

if save_choice == "yes":
    file = open("portfolio_summary.txt", "w")
    file.write("Stock Portfolio Summary\n")
    file.write("------------------------\n")
    for stock in portfolio:
        qty = portfolio[stock]
        price = stock_prices[stock]
        value = qty * price
        file.write(stock + " - " + str(qty) + " shares - $" + str(value) + "\n")
    file.write("------------------------\n")
    file.write("Total Investment: $" + str(total_investment) + "\n")
    file.close()
    print("Saved to portfolio_summary.txt")

print("\nThank you for using Stock Portfolio Tracker!")
