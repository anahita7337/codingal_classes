def atm():
    counter = 0
    maximum = 10000
    while withdrawal <= 0 or withdrawal >= maximum or counter <= 3:
        withdrawal = int(input(f"Enter the amount you want to withdraw (0 - {maximum}): "))
        print(f"Ask for an amount between 0 and {maximum}!")

        counter += 1
    if counter == 3:
        print("You have used all ")