def string_to_ascii(s):
    return [ord(char) for char in s]

def ascii_to_string(a):
    return ''.join(chr(val) for val in a)

def char_difference(c1, c2):
    return abs(ord(c1) - ord(c2))

s = "Hello"
print(string_to_ascii(s))

ascii_list = [72, 101, 108, 108, 111]
print(ascii_to_string(ascii_list))

print(char_difference('a', 'z'))