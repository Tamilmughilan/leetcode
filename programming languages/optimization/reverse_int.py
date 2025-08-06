def reverse_integer(x):
    reverse = 0
    sign = 1 if x >=0 else -1
    x = abs(x)

    while x != 0:
        reverse = reverse*10 + x%10 
    return sign*reverse

print(reverse_integer(1234))