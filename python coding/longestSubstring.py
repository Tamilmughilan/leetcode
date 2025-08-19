def longestSubstring(s):
    
    n = len(s)

    if n == 0:
        return 0
    
    i = 0
    j = 0
    max_length = 0
    seen = set()

    while j < n:

        if s[j] not in seen:
            seen.add(s[j])
            j += 1
            max_length = max(max_length, j-i)
        
        else:
            while s[j] != s[i]:
                seen.remove(s[i])
                i += 1
            seen.remove(s[i])
            i += 1

    return max_length

s = "asdfghakcvbnasdas"
print(longestSubstring(s))