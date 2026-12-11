print("=" * 8, "HOMEWORK COMPLETION TRACKER", "=" * 8, "\n")

tot_hmwk = 4
orignal_count = tot_hmwk
completed_count = 0
task_num = 1
safety_counter = 0

while task_num <= tot_hmwk:

    if task_num == 1:
        current_task = "drawing a parabola in Maths"
    elif task_num == 2:
        current_task = "completing the essay"
    elif task_num == 3:
        current_task = "drawing a landscape"
    elif task_num == 4:
        current_task = "practicing the piano"

    done = input(f"Did you finish {current_task}? (y/n): ").lower().strip()

    if done == "y":
        safety_counter = 0
        task_num += 1
        completed_count += 1
    elif done == "n":
        safety_counter += 1

    print(f"You have {tot_hmwk - completed_count} tasks left.")

    if safety_counter == 3:
        break

print("Summary:")
print(f"Orignal task count: {orignal_count}")
print(f"Completed task count: {completed_count}")
print(f"Remaining number of tasks: {tot_hmwk - completed_count}")
