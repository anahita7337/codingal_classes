# Works only if it is gaurenteed that all three numbers are different:
def max_num(a, b, c):
    if a > b and a > c:
        return a
    elif b > c and b > a:
        return b
    else: 
        return c
