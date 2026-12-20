# GROCERY COST COMPARISON TOOL
print("=== GROCERY COST COMPARISON TOOL ===")

# ---------- PART 1: what did this week's shop cost per person? ----------

rice_price = 12
milk_price = 4
fruit_price = 8
number_of_baskets = 2
family_members = 4

# Find the cost per person using this formula:

cost_per_person = (rice_price + milk_price + fruit_price) * number_of_baskets / family_members
print(f"The cost per person is {cost_per_person}$.")


# ---------- PART 2: can the items be shared equally? ----------
# Ask for total_items and people. Wrap both in int().

total_items = int(input("Enter the total number of items: "))
people = int(input("Enter the number of people: "))


# Use % to check: remainder 0 -> they divide equally.
# Otherwise say they do not, and show how many are left over.

left = total_items % people
if left == 0:
    print("They divide equally.")
else:
    print(f"{left} items are left over")

# ---------- PART 3: compare with three stores ----------
weekly_average = 72.5
store_a_average = 70
store_b_average = 75
store_c_average = 80


# Use and with if / elif / else to fill verdict:

if weekly_average < store_a_average and weekly_average < store_b_average and weekly_average < store_c_average:
    verdict = "cheaper than all three stores"
    print("Your weekly average is cheaper that all the stores.")
elif weekly_average > store_a_average and weekly_average > store_b_average and weekly_average > store_c_average:
    verdict = "more expensive than all three stores"
    print("Your weekly average is more expensive than all the stores.")
else:
    verdict = "somewhere in between the three stores"
    print("Your weekly average is somewhere between the stores.")

print("\n=== SUMMARY ===")
print("Cost per person this week:", cost_per_person)
print("Weekly average           :", weekly_average)
print("Verdict                  :", verdict)
