def countOcc(num,digit):
    if num == 0 and digit == 0:
        return 1
    
    count = 0
    while num > 0:
        if num%10 == digit:
            count += 1
        num //= 10
    return count

def countTimes(L,R,d,k):
    count = 0

    for num in range(L,R+1):
        if countOcc(num,d) == k:
            count += 1
    return count

L = 10
R = 25
d = 1
k = 1
print(countTimes(L,R,d,k))