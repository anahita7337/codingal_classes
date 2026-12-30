def calculate_change(paid, price):
    change = paid - price
    return change


snack_price = 25
print("=" * 8, "SNACK VENDING MACHINE", "=" * 8)
print(f"This snack costs {snack_price} units.")
print("Accepted coins: 1, 5, 10, 25\n")

tot_inserted = 0
coins_inserted = 0

while True:
    coin = int(input("Insert a coin (1, 5, 10, 25): "))

    if coin not in (1, 5, 10, 25):
        print("Invalid coin, try again!\n")
        continue

    tot_inserted += coin
    coins_inserted += 1
    print(f"Inserted {coin}. Total so far: {tot_inserted}\n")

    if tot_inserted >= snack_price:
        print("Enough money inserted!\n")
        break

change_due = calculate_change(tot_inserted, snack_price)

print("Dispensing your snack...")

if change_due == 0:
    pass
else:
    print(f"Here is your change: {change_due} units")

print("\n", "=" * 8, "PURCHASE SUMMARY", "=" * 8)
print(f"Snack price: {snack_price}")
print(f"Coins inserted: {coins_inserted}")
print(f"Total paid: {tot_inserted}")
print(f"Change given: {change_due}")
print("=" * 15)
print("\nThanks for you purchase!")
