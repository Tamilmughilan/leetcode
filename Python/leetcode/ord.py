def shift_char(text,shift):

    result = ""

    for char in text:
        if 'A' <= char <= 'Z':
            result += chr((ord(char)-ord('A') + shift)%26 + ord('A'))
        elif 'a' <= char <= 'z':
            result += chr((ord(char)-ord('a') + shift)%26 + ord('a'))
        else:
            result += char
    
    return result



text = str(input("Enter text : "))

shift = int(input("Enter shift : "))

print(shift_char(text,shift))