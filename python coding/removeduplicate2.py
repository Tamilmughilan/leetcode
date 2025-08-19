def removeDup2(arr):
    n = len(arr)

    if n <= 2:
        return n
    
    pointer = 2
    for i in range(2,n):
        if arr[i] != arr[pointer-2]:
            arr[pointer] = arr[i]
            pointer += 1
    
    return arr[:pointer]

arr = [1,2,2,3,3,3,45,45,56,56,67,67]
print(removeDup2(arr))