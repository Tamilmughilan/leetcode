def majority(nums):
    
    candidate = None
    count = 0
    for i in range(len(nums)):
        if count == 0:
            candidate = nums[i]
        count += 1 if nums[i] == candidate else -1

    count = nums.count(candidate)
    return candidate if count > len(nums) // 2 else None 

nums = [2,2,1,1,1,2,2]
print(majority(nums))