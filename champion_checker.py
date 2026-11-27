age = int(input("Enter your age: "))

if age >= 13:
    score = int(input("Enter your score: "))
    if score >= 500:
        missions = input("Have you completed all your missions? (y/n): ")
        missions = missions.lower().strip()

        if missions == "y":
            print("You are a gaming champion!")
        else: 
            print("Complete all missions first.")

    else: 
        print("Practice more.")

else:
    print("You are too young for this tournament!")