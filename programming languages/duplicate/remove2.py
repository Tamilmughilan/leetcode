def remove2(nums):
    if len(nums)<=2:
        return len(nums)

    p = 2
    for i in range(2,len(nums)):
        if nums[i] != nums[p-2]:
            nums[p] = nums[i]
            p += 1

    return nums[:p]

nums = [1,1,1,2,2,3]
print(remove2(nums))