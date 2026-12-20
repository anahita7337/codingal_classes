rows = 5
for i in range(rows):
    for j in range(i + 1):
        print("*", end="")
    print()
print()

rows = int(input("Enter the number or rows: "))
num = 1 # initialisation

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(num, end="  ")
        num += 1
    print()