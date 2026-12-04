test_value = 0

while True:
    print(test_value)

    if test_value == 5:
        break

    test_value += 1

total_work = 4
orignal_count = total_work
print(f"The value of orignal_count is {orignal_count}.")

completed_count = 0
work_num = 1

while work_num <= total_work:
    if work_num == 1:
        next_work = "making your bed"
    elif work_num == 2:
        next_work = "feeding the pet"
    elif work_num == 3:
        next_work = "taking out the trash"

    answer = input(f"Have you finished {next_work}? (y/n) ").lower().strip()

    if answer == "y":
        completed_count += 1
        work_num += 1
        print("Great job, the work is completed!")
    else:
        print("Finish it and check again.")

    print(f"Work remaining: {total_work - completed_count}")