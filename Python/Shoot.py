arr = [i for i in range(1,101)]

while arr:
    print(arr)
    if (len(arr)%2) != 0:
        arr = [arr[i] for i in range(len(arr)) if i%2 == 0]
        arr.pop(0)
    else:
        arr = [arr[i] for i in range(len(arr)) if i%2 == 0]

print(arr)

def last_remaining(n):
    return 2 * (n - (1 << (n.bit_length() - 1))) +1

ans = last_remaining(100)
print(ans)


