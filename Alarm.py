# Alarm clock countdown

def countdown(num):
    """this is a recursive function to count down to wake you up."""

    if num == 0:
        return "Wake up!"
    else:
        print(num)
        return countdown(num - 1)

print(countdown.__doc__)
print(countdown(4))