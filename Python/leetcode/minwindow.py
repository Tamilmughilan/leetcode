def minWindow(s,t):
    from collections import Counter
    if not s or not t:
        return ""
    
    min_window = ""
    t_count = Counter(t)
    s_count = Counter()
    required = len(t_count)
    formed = 0
    left = 0
    right = 0
    min_len = float('inf')

    while right < len(s):
        s_count[s[right]]+=1
        if s[right] in t_count and s_count[s[right]] == t_count[s[right]]:
            formed += 1
        while left<=right and formed == required:
            if right-left+1 <min_len:
                min_len = right-left+1
                min_window = s[left:right+1]
            s_count[s[left]] -= 1
            if s[left] in t_count and s_count[s[left]]<t_count[s[left]]:
                formed -= 1

            left +=1

        
        right += 1
    
    return min_window


    


s = "ADOBECODEBANC"
t = "ABC"

print(minWindow(s,t))