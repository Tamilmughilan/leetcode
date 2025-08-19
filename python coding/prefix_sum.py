def prefix_sum(arr):

    n = len(arr)
    p_arr = [0]*n
    p_arr[0] = arr[0]
    for i in range(1,n):
        p_arr[i] = arr[i] + p_arr[i-1]
    
    return p_arr

def subarr_sum(arr,left,right):

    result = prefix_sum(arr)
    return result[right] - result[left-1]


arr = [12,34,21,433,65467,23,5,5]
print(prefix_sum(arr))
print(subarr_sum(arr,2,6))