def removeDup(arr):
    
    n = len(arr)

    if n == 0:
        return 0
    
    if n == 1:
        return 1
    
    pointer = 0
    for j in range(1,n):
        if arr[pointer] != arr[j]:
            pointer += 1
            arr[pointer] = arr[j]

    return arr[:pointer+1] 


arr = [1,1,2,3,4,5,5,6,6,6,7,8]
print(removeDup(arr))