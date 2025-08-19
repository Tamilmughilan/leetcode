def lexArray(nums,k):
    n = len(nums)

    for i in range(n):
        if k == 0:
            break

        max_pos = i
        max_ele = nums[i]

        for j in range(i+1, min(n, i+k+1)):
            if nums[j] > max_ele:
                max_ele = nums[j]
                max_pos = j

        #bubble up
        while max_pos > i and k > 0:
            nums[max_pos], nums[max_pos-1] = nums[max_pos-1],nums[max_pos]
            max_pos -= 1
            k -= 1
    return nums


nums = [4, 5, 2, 1, 3]
k = 3
print(lexArray(nums,k))