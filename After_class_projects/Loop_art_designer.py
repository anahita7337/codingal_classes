# Print title:
print("=" * 8, "Welcome to Loop Art Designer", "=" * 8)

# Get the number of rows:
row1 = int(input("\nEnter the number of rows for the Pyramid: "))

# More like a right triangle:
for i in range(row1):
    for j in range(i + 1):
        print("*", end=" ")
    print()

# Floyd's Triangle:
row2 = int(input("\nEnter the number of rows for the Floyd's Triangle: "))
init = 1  # Counter for the pyramid

for i in range(row2):
    for j in range(i + 1):
        print(init, end=" ")
        init += 1
    print()

# Diamond:
row3 = int(input("\nEnter the row size for the complete Diamond: "))

# Divide the rows in upper and lower half:
if row3 % 2 == 0:
    upper_half = lower_half = row3 // 2
else:
    upper_half = row3 // 2 + 1
    lower_half = row3 - upper_half

# Print the upper half:
for i in range(upper_half):
    print(" " * (upper_half - i) + "*" * (2 * i - 1))

# Print the lower half:
for i in range(lower_half - 1, 0, -1):
    print(" " * (lower_half - i) + "*" * (2 * i - 1))
