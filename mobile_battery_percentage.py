# mobile battery is decreasing
# start with battery = 100%
# Decrease the battery 10% each time
# display remaining battery
# stop: battery = 0%
# display: battery empty

mobile_battery = 100

while mobile_battery != 0:
    mobile_battery -= 10
    print(f"Remaining battery: {mobile_battery}")
print("Your battery is 0.")
