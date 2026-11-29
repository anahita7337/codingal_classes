print("Welcome to HOLIDAY ACTIVITY PLANNER!")
print("Step 1: Pick your holiday type.")
print("1 - Beach holiday")
print("2 - Mountain holiday")
print()

choice = int(input("Enter your holiday type (1/2): ").strip())

if choice == 1:
    print("Step 2: Pick an activity.")
    print("1 - Swimming")
    print("2 - Sandcastle building")
    print()

    beach_activity = int(input("Enter your activity type (1/2): ").strip())

    if beach_activity == 1:
        print("You picked swimming.")
    elif beach_activity == 2:
        print("You picked sandcastle building.")
    else:
        print("Please enter a 1 or 2!")

elif choice == 2:
    print("Step 2: Pick an activity.")
    print("1 - Hiking")
    print("2 - Camping")
    print()

    mountain_activity = int(input("Enter your activity type (1/2): ").strip())

    if mountain_activity == 1:
        print("You picked hiking.")
    elif mountain_activity == 2:
        print("You picked camping.")
    else:
        print("Please enter a 1 or 2!")

else:
    print("Please enter a 1 or 2!")