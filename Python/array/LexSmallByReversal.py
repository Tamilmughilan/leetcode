def lexicographically_smallest_with_reversals(arr, m):
    """
    Make array lexicographically smallest using at most M subarray reversals.
    Greedy approach: try to move smallest elements forward.
    Time: O(n²*m), Space: O(n)
    """
    if m == 0:
        return arr.copy()
    
    arr = arr.copy()  # Don't modify original
    n = len(arr)
    reversals_used = 0
    
    # Greedy: for each position, try to get the smallest possible element
    for i in range(n):
        if reversals_used >= m:
            break
            
        # Find the smallest element in remaining positions
        min_val = arr[i]
        min_pos = i
        
        for j in range(i + 1, n):
            if arr[j] < min_val:
                min_val = arr[j]
                min_pos = j
        
        # If smallest element is not at current position, reverse to bring it
        if min_pos > i and reversals_used < m:
            # Reverse subarray from i to min_pos
            arr[i:min_pos+1] = reversed(arr[i:min_pos+1])
            reversals_used += 1
    
    return arr, reversals_used

arr12 = [3, 1, 4, 2, 5]
m = 2
result, reversals = lexicographically_smallest_with_reversals(arr12, m)
print(f"Original array: {arr12}")
print(f"Maximum reversals: {m}")
print(f"Result: {result}")
print(f"Reversals used: {reversals}")
