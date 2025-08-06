def find_sqrt(num):
    if num == 0 or num == 1:
        return num
    
    left = 0
    right = num
    while left <= right:
        mid = (left+right)//2

        if mid*mid == num:
            return mid
        elif mid*mid < num:
            left = mid + 1
            ans = mid
        else:
            right = mid - 1
    return ans


print(find_sqrt(16))