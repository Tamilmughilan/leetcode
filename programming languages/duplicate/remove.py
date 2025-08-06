def remove_duplicates(nums):
    if len(nums) == 0:
        return 0
    
    if len(nums) == 1:
        return 1

    pointer = 0
    for i in range(1,len(nums)):
        if nums[pointer] != nums[i]:
            pointer += 1
            nums[pointer] = nums[i]
    
    return nums



nums = [1,2,2,3,3,3,45,56,67]

print(remove_duplicates(nums))