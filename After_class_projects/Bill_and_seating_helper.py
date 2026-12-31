def tot_bill(bill_amonut, tip_perc):
    final_bill = round(bill_amonut * (1 + tip_perc / 100), 2)

    return final_bill


bill_amount = 150
tip_perc = 20

final_bill = tot_bill(bill_amount, tip_perc)
print(
    "=" * 10,
    "YOUR BILL",
    "=" * 10,
    "\n"
    f"Bill amount: {bill_amount}\n"
    f"Tip percentage: {tip_perc}\n"
    f"Final bill: {final_bill}\n",
)


def seating_arrangements(guests):
    """========== Number of seating arragements for all guests =========="""
    if guests in (0, 1):
        return 1

    else:
        return guests * seating_arrangements(guests - 1)


print(seating_arrangements.__doc__)
print(f"Seating arrangements for 1 guest: {seating_arrangements(1)}")
print(f"Seating arrangements for 2 guests: {seating_arrangements(2)}")
print(f"Seating arrangements for 3 guests: {seating_arrangements(3)}")
print(f"Seating arrangements for 5 guests: {seating_arrangements(5)}")
