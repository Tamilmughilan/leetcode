def twoSum(arr,target):
    left = 0
    right = len(arr) - 1

    arr.sort()

    while left < right:
        temp = arr[left] + arr[right]
        if temp == target:
            return arr[left],arr[right]
        elif temp > target:
            right -= 1
        else:
            left += 1

arr= [4,1,2,3,4]
left,right = twoSum(arr,4)
print(left,right)