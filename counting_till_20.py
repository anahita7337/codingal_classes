for i in range(1, 21):
    if i % 3 == 0:
        continue

    if i == 17:
        break

    print(i)


def check_marks():
    while True:
        marks = int(input("Enter you marks: "))
        if marks < 0 or marks > 100:
            print("Enter a valid number of marks")
            continue
        break

    if marks >= 85:
        print("Awesome!")

    elif marks >= 60:
        print("Great!")

    elif marks >= 40:
        print("You can do better!")

    else:
        print("Study for your exam next time!")


check_marks()
