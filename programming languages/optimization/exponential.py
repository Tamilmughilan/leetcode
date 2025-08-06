def exponential(x,y):
    result = 1
    while y > 0:
        if y % 2 == 1:
            result *= x
        x *= x
        y //= 2
    
    return result

print(exponential(2,10))