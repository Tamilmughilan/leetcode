def twoSum(nums,target):
    left = 0
    right = len(nums)-1

    nums.sort()

    while left < right:
        
        curr_sum = nums[left] + nums[right]

        if curr_sum == target:
            return [(nums[left],nums[right]),(left,right)]
        
        elif curr_sum < target:
            left += 1

        else:
            right -= 1

nums = [34,65,9,23,54,90]
target = 99
print(twoSum(nums,target))