def reverse_array(arr):
    n = len(arr)
    left = 0 
    right = n-1
    while left<right:
        arr[left],arr[right] = arr[right],arr[left]
        left+=1
        right-=1




arr = [1,2,3,4,5,6,7]
print(arr)
reverse_array(arr)
print(arr)
