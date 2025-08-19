def maxSubarray(arr,k):
    moving_sum = sum(arr[:k])
    max_sum = sum(arr[:k])
    n = len(arr)

    for i in range(k,n):
        moving_sum += arr[i] - arr[i-k]
        max_sum = max(moving_sum,max_sum)
    
    return max_sum

arr = [3,65,78,98,4,2,5,7,45,76,45,65]
window = 3
print(maxSubarray(arr,window))