def water_trap(heights):
    
    if not heights:
        return 0
    
    n = len(heights)
    left = 0
    right = n-1

    left_max = heights[left]
    right_max = heights[right]

    quantity = 0

    while left < right:

        if left_max < right_max:
            left += 1
            left_max = max(left_max,heights[left])
            quantity += left_max - heights[left]
        
        else:
            right -= 1
            right_max = max(right_max, heights[right])
            quantity += right_max - heights[right]

    return quantity


heights = [0,1,0,2,0,1,0,3,1,2,1]
print(water_trap(heights))