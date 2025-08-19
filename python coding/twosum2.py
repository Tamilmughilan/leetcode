def two_sum(target,arr):
    freq_dict = {}

    for i,num in enumerate(arr):
        complement = target - nums[i]
        if complement in freq_dict:
            return(freq_dict[complement],i)
        freq_dict[num] = i

    return []

target = 27
nums= [34, 23, 4, 12, 453, 4, 23]
print(two_sum(target,nums))   