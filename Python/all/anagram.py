def isAnagram(s1,s2):
    
    n = len(s1)
    m = len(s2)

    if n != m:
        return False
    
    mask = [0]*26
    for i in range(n):
        char1 = s1[i]
        char2 = s2[i]
        pos1 = ord(char1) - ord('a')
        pos2 = ord(char2) - ord('a')
        mask[pos1] += 1
        mask[pos2] -= 1
    
    return all(count == 0 for count in mask)

    


s1 = "silent"
s2 = "listen"
print(isAnagram(s1,s2))