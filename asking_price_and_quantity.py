# ask price and quantity
while True:
    try:
        price = float(input("Enter the price of your item: "))
        quantity = int(input("Enter the quantity of the item: "))

    except ValueError:
        print("Please enter a number.")

    else:
        print("Price:", price)
        print("Quantity:", quantity)
        break

    finally:
        print("This will print anyway.")
