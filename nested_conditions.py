print("Welcome to ride bulider!")
print("Step 1: Pick your vehicle.")
print("1 - Bike")
print("2 - Car")
print()

choice = int(input("Enter 1 or 2: "))
print()

if choice == 1:
    print("Step 2: Pick you bike type.")
    print("1 - Scooty")
    print("2 - Mountain bike")
    print()

    bike_type = int(input("Enter 1 or 2: "))
    print()

    if bike_type == 1:
        print("You picked Scooty.")
        print("Top speed: 80 km/h")
        print("Best for: city roads")
    else:
        print("You picked Mountain bike.")
        print("Top speed: 40 km/h")
        print("Best for: off road trails")

elif choice == 2:
    print("Step 2: Pick your car type.")
    print("1 - Mercedes")
    print("2 - BMW")

    car_type = int(input("Enter 1 or 2: "))
    print()

    if car_type == 1:
        print("You picked Mercedes.")
        print("Top speed: 250 km/h")
        print("Number of seats: 5")
    else:
        print("You picked BMW.")
        print("Top speed: 300 km/h")
        print("Number of seats: 5")

else:
    print("That wasn't a valid choice. Please enter 1 or 2.")
