# n = int(input("Enter the number who's sum you want to find: "))

# sum = 0

# for i in range(1, n+1):
#     sum += i
#     print("The sum is", sum)

# name = input("Enter your name: ")

# name_reverse = ""

# for i in name:
#     name_reverse = i + name_reverse

# print(name)
# print(name_reverse)

x = int(input("Enter a number: "))

print("Numbers from {0} to {1} are: ".format(x, 1))

for i in range(x, 0, -2):
    print(i)