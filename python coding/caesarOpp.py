def opposite_alphabet(s):
    result = []

    for char in s:
        if char.isalpha():
            shift_base = ord('A') if char.isupper() else ord('a')
            new_char = chr(shift_base + (25 - (ord(char) - shift_base)))
            result.append(new_char)
        else:
            result.append(char)
    
    return ''.join(result)


s = "Hello, World!"
print(opposite_alphabet(s))