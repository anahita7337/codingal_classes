import random as rndm

low = 1
high = 50

secret_num = rndm.randint(low, high)

print("======== Number Guessing Game ========\n")

win = False
tot_guess = 5
current_guess = tot_guess

# Ranges for hot and cold:
cold = 15
warm = 10
hot = 5

while current_guess > 0 and not win:

    # Ask the user for their guess:
    guess = int(input(f"Enter a number between {low} and {high}: "))

    # Filter out invalid guesses:
    if guess < low or guess > high:
        print("Enter a guess within the range!\n")
        continue

    current_guess -= 1

    # Check if the user's guess was correct and end loop if True:
    if guess == secret_num:
        print(f"You guessed the number in {tot_guess - current_guess} tries.\n")
        win = True
        continue

    # Calculate the distance to check whether the guess is hot or cold:
    distance = secret_num - guess 
    if distance < 0:
        distance = -distance

    # Print according messages:
    if distance <= hot:
        print("Your guess is hot.🔥")

    elif distance <= warm:
        print("Your guess is warm.🌡️")

    elif distance <= cold:
        print("Your guess is cold.🥶")

    else:
        print("Your guess is ice cold.🧊")

    print("Your current live(s):", "❤️" * current_guess, "\n")

print("\n======== Results ========")
if win:
    print("You won.")
else:
    print("You lost.")

print(f"The correct number was: {secret_num}")