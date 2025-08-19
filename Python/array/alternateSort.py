def alternateSort(nums):
    nums.sort()
    n = len(nums)
    left = 0
    right = n - 1
    max_ele = nums[right] + 1

    for i in range(n):

        if i % 2 == 0: 
            nums[i] += (nums[right] % max_ele) * max_ele
            right -= 1
        
        else:
            nums[i] += (nums[left] % max_ele) * max_ele
            left += 1

    for i in range(n):
        nums[i] //= max_ele
    
    return nums


num = [1,2,3,4,5,7,8,10]
print(alternateSort(num))