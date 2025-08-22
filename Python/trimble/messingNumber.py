def missingNo1(nums):
    n = len(nums) + 1

    xor_sum = 0
    for i in range(1,n+1):
        xor_sum ^= i
    
    for num in nums:
        xor_sum ^= num
    return xor_sum


