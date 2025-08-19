import math

def mx_gcd(nums):

    if len(nums) <= 1:
        return 0
    
    max_gcd = 0
    delete_ind = -1
    n = len(nums)

    for i in range(n):
        remaining = nums[:i] + nums[i+1:]

        curr_gcd = remaining[0]
        for num in remaining[1:]:
            curr_gcd = math.gcd(curr_gcd,num)
            if curr_gcd == 1:
                break
    
        if curr_gcd > max_gcd:
            max_gcd = curr_gcd
            delete_ind = i

    return max_gcd,delete_ind

arr11 = [12, 18, 6, 9]
print(mx_gcd(arr11))