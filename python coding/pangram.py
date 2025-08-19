def is_pangram(s):
    
    s = s.lower()

    alphabets = set("abcdefghijklmnopqrstuvwxyz")

    return alphabets.issubset(set(s))

sentence = "The quick brown fox jumps over the lazy dog"
print(is_pangram(sentence))