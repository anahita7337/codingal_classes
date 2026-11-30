# ================================
# POWER CALCULATOR
# ================================

print("=== Power Calculator ===")

# ---------- PART 1: ask the two questions ----------
base = int(input("Enter your base number: "))
exponent = int(input("Enter your exponent: "))

# ---------- PART 2: the running total ----------
# Start result at one and not zero because you need to multiply. Multiplying any number with zero still gives you zero.
result = 1

# ---------- PART 3 + 4: the loop that multiplies ----------

for i in range(1, exponent + 1):
    result *= base
    print(f"Step {i}: result = {result}")


# ---------- PART 5: the answer ----------
print(f"Answer: {base} to the power {exponent} is {result}.")
