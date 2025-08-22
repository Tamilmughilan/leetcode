def canFormPalindrome(s):

    mask = [0]*26

    for char in s:
        pos = ord(char) - ord('a')

        if mask[pos]:
            mask[pos] -= 1
        else:
            mask[pos] += 1
    
    summ = sum(mask)

    if summ == 1 or summ == 0:
        return True
    else:
        return False
    

print(canFormPalindrome('aab'))
print(canFormPalindrome('ab'))
print(canFormPalindrome('aabbcc'))
print(canFormPalindrome('abcba'))
