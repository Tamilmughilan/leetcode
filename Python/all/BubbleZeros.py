def bubbleZero(nums):
    non_zero = 0

    for i in range(len(nums)):
        if nums[i] != 0:
            nums[non_zero] = nums[i]
            non_zero += 1
    
    while non_zero < len(nums):
        nums[non_zero] = 0
        non_zero += 1
    
    return nums

nums = [0,1,0,2,0,12,24,35]
print(bubbleZero(nums))