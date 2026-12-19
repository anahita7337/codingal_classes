# ================================
# GROCERY BILLING QUEUE
# ================================

print("=== Grocery Billing Queue ===\n")

price_bands = {"Low price items": 0, "Medium price items": 0, "High price items": 0}

customers_served = 0
total_sales = 0

billing = True

while billing:
    name = input("Enter customer name: ")
    item_count = int(input("Enter the number of items you are buying: "))

    if item_count <= 0:
        print("This is an invalid number of items.")
        continue

    customer_total = 0
    item_num = 1

    while item_num <= item_count:
        item_name = input("Enter you item's name: ")
        item_price = int(input("Enter the price of the item: "))
        item_quantity = int(input("Enter the quantity of that item: "))

        if item_price <= 0 or item_quantity <= 0:
            print("Invalid price or quantity.")
            continue

        item_total = item_price * item_quantity
        print(f"{item_name}: {item_price} * {item_quantity} = {item_total}")

        customer_total += item_total

        if item_price < 50:
            category = "Low price items"
        elif item_price <= 100:
            category = "Medium price items"
        else:
            category = "High price items"

        price_bands[category] += item_quantity

        item_num += 1
        print()

    customers_served += 1
    total_sales += customer_total

    print(f"Your total: {customer_total}")

    next_customer = input("Next customer? (y/n): ")
    if next_customer != "y":
        billing = False

    print()

for lable, total in price_bands.items():
    print(lable)

    for bar in range(total):
        print("=", end="")
    print()
