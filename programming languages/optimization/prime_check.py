import math

def prime_check(num):
    if num <= 1:
        return False
    
    upper_bound = int(math.sqrt(num))
    for i in range(2,upper_bound):
        if num % i == 0:
            return False
    return True

print(prime_check(14))