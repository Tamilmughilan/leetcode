import math
def isPrime(num):

    if num <= 1:
        return False
    if num <= 2:
        return True
    
    if num%2 == 0:
        return False
    
    upper = int(math.sqrt(num)+1)
    for i in range(3,upper,2):
        if num % i == 0:
            return False
    
    return True

print(isPrime(7))
    
    