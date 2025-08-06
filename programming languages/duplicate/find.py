def find_duplicates(nums):
    slow = nums[0]
    fast = nums[nums[0]]

    while slow != fast:
        slow = nums[slow]
        fast = nums[nums[fast]]
    
    slow = 0
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]

nums = [1,2,3,21,1,10]
find_duplicates(nums)