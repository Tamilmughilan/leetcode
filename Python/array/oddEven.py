def oddEven(nums):
    
    #find even numbers
    even_count = 0
    n = len(nums)
    swaps = 0
    for num in nums:
        if num % 2 == 0:
            even_count += 1
    
    for i in range(even_count):
        if nums[i]%2 == 1:
            j = i+1
            while j < n and nums[j]%2 == 1:
                j += 1
            
            if j == n:
                return -1
            
            while j > i:
                nums[j],nums[j-1] = nums[j-1],nums[j]
                swaps += 1
                j -= 1
    return swaps

            

    
nums = [4, 2, 5, 7, 6, 1,8,9]
print(oddEven(nums))