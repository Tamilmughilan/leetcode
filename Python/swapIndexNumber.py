num = 742381

n = 2
n2 = 5
dig = num //10
dig2 = num//(10**4)

print(dig)
print(dig2)

nn = dig%10
nn2 = dig2%10

print(nn)
print(nn2)

num = num - 10**(n2-1) * nn2 - 10**(n-1) *nn
num = num + 10**(n2-1) * nn + 10**(n-1) *nn2

print(num)
print(num)

