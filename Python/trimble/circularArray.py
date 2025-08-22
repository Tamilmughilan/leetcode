
def circularArray(arr):

    total = 0
    curr = 0
    start = 0

    for i in range(len(arr)):

        total += arr[i]
        curr += arr[i]

        if curr < 0:
            curr = 0
            start = i+1
    
    return start if total >= 0 else -1

arr = [1,-2,3,4,-1]
print(circularArray(arr))