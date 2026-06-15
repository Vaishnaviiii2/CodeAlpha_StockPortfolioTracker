stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 300
}

stock_name = input("Enter Stock Name: ").upper()
quantity = int(input("Enter Quantity: "))

if stock_name in stocks:
    price = stocks[stock_name]
    total_value = price * quantity

    print("Total Investment Value:", total_value)

    with open("portfolio.txt", "w") as file:
        file.write(f"Stock: {stock_name}\n")
        file.write(f"Quantity: {quantity}\n")
        file.write(f"Total Value: {total_value}")

    print("Data saved to portfolio.txt")

else:
    print("Stock Not Found!")
    