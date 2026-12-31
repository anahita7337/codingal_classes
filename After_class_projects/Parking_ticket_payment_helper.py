def calculate_change(paid, price):
    change = paid - price
    return change


ticket_price = 30
tot_inserted = 0
coins_inserted = 0

print("Accepted coins: 1, 5, 10, 25")

while True:
    coins = int(input("Enter a coin (1, 5, 10, 25): "))

    if coins not in (1, 5, 10, 25):
        print("This coin cannot be accepted!\n")
        continue

    tot_inserted += coins
    coins_inserted += 1

    print(f"Your running total: {tot_inserted}")

    if tot_inserted >= ticket_price:
        print("That's enough! You can stop inserting coins now.")
        break

change_due = calculate_change(tot_inserted, ticket_price)

if change_due == 0:
    pass
else:
    print(f"Change due: {change_due}")

print(
    "=" * 10,
    "FINAL BILL",
    "=" * 10,
    "\n"
    f"Ticket price: {ticket_price}\n"
    f"Number of coins inserted: {coins_inserted}\n"
    f"Total paid: {tot_inserted}\n"
    f"Change given: {change_due}",
)
