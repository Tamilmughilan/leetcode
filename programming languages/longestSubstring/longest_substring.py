def longest_substring(s):
    char_map = {}
    start, max_len = 0, 0
    for i,char in enumerate(s):
        if char in char_map and start <= char_map[char]:
            start = char_map[char] + 1
        max_len = max(max_len, i-start+1)
        char_map[char] = i
    return max_len



s = "asdkfuhguiaeghfhudjufgbasd"
print(longest_substring(s))