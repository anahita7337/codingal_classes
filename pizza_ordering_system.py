pizza_size = input("Enter a pizza size (small, medium, large): ")
pizza_size = pizza_size.lower().strip()
extra_cheese = input("Do you want extra cheese (y/n): ")
extra_cheese = extra_cheese.lower().strip()
is_premium = input("Are you a premium member (y/n): ")
is_premium = is_premium.lower().strip()

if pizza_size == "small":
    cost = 100
elif pizza_size == "medium":
    cost = 200
elif pizza_size == "large":
    cost = 300
else:
    print("That size doesn't exist.")

if extra_cheese == "y":
    cost += 50

if is_premium == "y":
    cost *= 0.9

print("=" * 8, "YOUR BILL", "=" * 8)
print(f"Pizza size: {pizza_size}")
print(f"Extra cheese: {extra_cheese}")
print(f"Premium member: {is_premium}")
print(cost, "$")