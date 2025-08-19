def max_prod(nums):
    if not nums:
        return 0
    maxP = minP = res = nums[0]

    for num in nums[1:]:

        if num < 0:
            maxP, minP = minP, maxP
        
        maxP = max(num, maxP*num)
        minP = min(num, minP*num)
        
        res = max(res, maxP)
    return res


nums = [-2,3,-4,5,8,-9]
print(max_prod(nums))