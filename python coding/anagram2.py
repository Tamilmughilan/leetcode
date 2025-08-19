def anagram(s1,s2):
    
    n = len(s1)
    m = len(s2)

    if n != m:
        return False
    
    freq1 = [0]*26
    freq2 = [0]*26

    for char in s1:
        if 'a' <= char <= 'z':
            freq1[ord(char) - ord('a')] += 1
        elif 'A' <= char <= 'Z':
            freq1[ord(char) - ord('A')] += 1
    
    for char in s2:
        if 'a' <= char <= 'z':
            freq2[ord(char) - ord('a')] += 1
        elif 'A' <= char <= 'Z':
            freq2[ord(char) - ord('A')] += 1
    
    for i in range(26):
        if freq1[i] != freq2[i]:
            return False
    
    return True

s1 = "silent"
s2 = "listnn"
print(anagram(s1,s2))