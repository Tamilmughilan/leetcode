str = "hello"
char = "a"

def is_present(str,char):
    mask = 0
    for ch in str:
        mask |= 1<< (ord(ch) - ord("a"))

    return (mask >> (ord(char) - ord('a'))) & 1

print(is_present(str,char))
