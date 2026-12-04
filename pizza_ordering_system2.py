order = "y"

while order != "n":
    order = input("Would you like to order a pizza? (y/n) ").lower().strip()
    if order == "y":
        print("Your order is being prepared.")
    elif order == "n":
        print("Thank you for coming.")
