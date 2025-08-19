def caesar_cipher(s,shift):
    result = []

    for char in s:
        if char.isalpha():
            shift_base = ord('A') if char.isupper() else ord('a')
            
            new_char = chr((ord(char) - shift_base + shift)%26 + shift_base)
            result.append(new_char)
        
        else:
            result.append(char)
    
    return ''.join(result)

def caesar_decipher(s, shift):

    return caesar_cipher(s, -shift)

s = "Shifting char, without shifting!"
new_s = caesar_cipher(s,3)
print(new_s)

print(caesar_decipher(new_s,3))