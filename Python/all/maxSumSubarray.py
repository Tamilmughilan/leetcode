def maxSumSubarray(nums,k):
    slide_sum = sum(nums[:k])
    max_sum = slide_sum

    for i in range(k,len(nums)):
        slide_sum += nums[i]- nums[i-k]
        max_sum = max(max_sum,slide_sum)
    
    return max_sum


nums = [1,2,3,4,5]
k = 3
print(maxSumSubarray(nums,k))