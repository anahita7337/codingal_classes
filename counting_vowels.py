name = input("Enter your name: ").lower().strip()

vowels = {"a", "e", "i", "o", "u"}

sum = 0

for i in name:
    if i in vowels:
        sum += 1

print(sum)