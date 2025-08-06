def find2(nums):
    char_map = {}
    for num in nums:
        if num not in char_map:
            char_map[num] = 1
        else:
            return False
    return True



nums = [1,2,3,4,5]
print(find2(nums))