def longest_ss(string):
    
    max_len = 0
    left = 0
    freq_dict = {}

    for right in range(len(string)):
        if string[right] in freq_dict:
            left = max(left,freq_dict[string[right]]+1)
        
        freq_dict[string[right]] = right
        max_len = max(max_len,right-left+1)
    
    return max_len


string = str(input("Enter string : "))
print(longest_ss(string))