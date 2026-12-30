# each pizza (3): 250
# 10% delivery charges

def billing_charges(num, price, perc):
    total = price * num * (1 + perc)
    total = round(total, 2)
    print(f"Your total is: ${total}")

billing_charges(3, 250, 0.1)