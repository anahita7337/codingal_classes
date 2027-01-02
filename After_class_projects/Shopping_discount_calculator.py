# ================================
# SHOPPING DISCOUNT CALCULATOR
# ================================

# ---------- PART 1: retry loop ----------
valid = False
# Start a while loop that runs while valid is False:
while not valid:

    # ---------- PART 2: input and calculation ----------
    # Start a try block. Inside it:
    try:

        #   Ask for the bill, and turn it into a number with float().
        bill = float(input("Enter your bill: "))

        #   Ask for the discount percent, and turn it into a number with float().
        discount = int(input("Enter the discount percentage: "))

        #   Check that discount is between 0 and 100
        if discount < 0 or discount > 100:
            raise ValueError

        #   Ask for the number of people, and turn it into a whole number with int().
        num_people = int(input("Enter the number of people: "))

        #   Work out the discount amount, the final bill and what each person pays.
        discount_amount = discount / 100
        final_bill = bill * (1 - discount_amount)
        bill_per_person = final_bill / num_people

    # ---------- PART 3: handle errors ----------
    # except ValueError: print a message about typing numbers only.
    except ValueError:
        print("\nPlease enter a reasonable figure.")

    # except ZeroDivisionError: print a message that people cannot be 0.
    except ZeroDivisionError:
        print("\nThe number of people cannot be zero.")

    # ---------- PART 4: else and finally ----------
    # else: print the final bill and what each person pays, then set valid = True.
    else:
        print("=" * 10, "FINAL BILL", "=" * 10)
        print(f"Final bill: {final_bill}")
        print(f"Bill per person: {bill_per_person}")
        valid = True

    # finally: print "Attempt finished."
    finally:
        print("Attempt finished.\n")
