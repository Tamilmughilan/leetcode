def dutchFlagSort(nums):
    left= mid = 0
    right = len(nums) - 1

    #Use the mid to place 0 and 2

    while left <= right:

        if nums[mid] == 0:
            nums[left],nums[mid] = nums[mid], nums[left]
            left += 1
            mid += 1
        
        #if mid is 1
        elif nums[mid] == 1:
            mid += 1
        
        else:

            nums[mid],nums[right] = nums[right],nums[mid]
            
            right -= 1
    return nums
        
nums = [2, 0, 2, 1, 1, 0]
print(dutchFlagSort(nums))