def plus_one(nums):

    if nums[-1] < 9:
        nums[-1] += 1
    n = len(nums)
    carry = 1
    for i in range(n-1,-1,-1):
        s = nums[i] + carry
        nums[i] = s % 10
        carry = s // 10
        if carry == 0:
            break
    if carry:
        nums.insert(0,carry)
    
    
    return nums

nums = [9,9]
print(plus_one(nums))