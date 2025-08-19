def isRotated(nums):
    breaks = 0

    for i in range(len(nums)):
        if nums[i] > nums[(i+1)%len(nums)]:
            breaks += 1

    return False if breaks > 1 else True 


nums = [4,5,6,2,6,3]
print(isRotated(nums))