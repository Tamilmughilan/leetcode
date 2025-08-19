from collections import Counter
def shortest(s,word):

    if not s or not word:
        return ""
    
    #required 
    word_count = Counter(word)
    required = len(word_count)
    s_count = {}

    min_val = float('inf')
    left = right = 0
    min_left = 0
    formed = 0

    while right < len(s):
        char = s[right]
        s_count[char] = s_count.get(char,0)+1

        if char in word_count and s_count[char] == word_count[char]:
            formed += 1
        
        while left <= right and formed == required:
            char = s[left]
            if right - left + 1 < min_val:
                min_val = right-left+1
                min_left = left

            s_count[char] -= 1
            if char in word_count and word_count[char] > s_count[char]:
                formed -= 1

            left += 1
        
        right += 1
    
    if min_val != float('inf'):
        return s[min_left:min_left+min_val]
    else:
        return ""




s = "ADOBECODEBANC"
word = "ABC"
print(shortest(s,word))
