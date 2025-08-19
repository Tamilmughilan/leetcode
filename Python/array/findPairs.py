def findPairs(nums,target):

    seen = set()
    res = []

    for num in nums:
        complement = target - num
        if complement in seen:
            res.append((complement,num))
        seen.add(num)
    return res

nums = [1,5,7,-1,5]
print(findPairs(nums,6))