def greeting_customer():
    print("Welcome to the Art Store")
    print("Find the exact supplies you need in the blink of an eye.")


greeting_customer()

price_per_item = float(input("Enter the price per art item: "))
num_item = int(input("Enter the number of items bought: "))


def calculate_total(price, items):
    total = price * items
    return total


total_cost = calculate_total(price_per_item, num_item)
rounded_total = round(total_cost, 2)

print(f"Total cost: {total_cost}")

amount_paid = float(input("Enter the amount paid: "))


def calculate_change(paid, total):
    change = total - paid
    return change


change = calculate_total(amount_paid, rounded_total)
rounded_change = round(change, 2)

big_order = 10


def thank_you_message(items, big):
    if items >= big:
        return "You grabbed quite a few art supplies! Thanks for shopping here and it'd be a pleasure to see you again!"

    else:
        return "Thanks for shopping here!"


closing_message = thank_you_message(num_item, big_order)

print()
print("=" * 8, "Art Store Receipt", "=" * 8)
print(f"Price per item: {price_per_item}")
print(f"Items bought: {num_item}")
print(f"Total cost: {rounded_total}")
print(f"Amount paid: {amount_paid}")
print(f"Change due: {rounded_change}")
print(closing_message)
print("=" * 20)
