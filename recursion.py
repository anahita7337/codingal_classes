def total_calc(bill_amount, tip_perc):
    total = bill_amount * (1 + 0.01 * tip_perc)
    total = round(total, 2)
    print(f"Please pay ${total}!")

total_calc(150, 20)

print()
def cube(num):
    return num ** 3

def by_three(num):
    if num % 3 == 0:
        return cube(num)
    else:
        return False

print(by_three(9))
print(by_three(4))

print()
def factorial(x):
    """this is a recursive function to find the factorial of an integer"""

    if x in (0, 1):
        return 1
    else:
        return x * factorial(x - 1)

print(factorial.__doc__)
print(f"The factorial of 0: {factorial(0)}")
print(f"The factorial of 1: {factorial(1)}")
print(f"The factorial of 2: {factorial(2)}")
print(f"The factorial of 5: {factorial(5)}")
print(f"The factoral of 10: {factorial(10)}")

