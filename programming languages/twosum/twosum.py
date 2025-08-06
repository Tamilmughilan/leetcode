def two_sum(nums,target):
    num_map = {}
    for i,num in enumerate(nums):
        complement = target - nums[i]
        if complement in num_map:
            return [num_map[complement],i]
        num_map[num] = i
    return []

nums = [34,65,2,12,453,4,23]
target = 27

print(two_sum(nums,target))