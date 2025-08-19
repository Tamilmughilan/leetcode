from collections import Counter

def most_frequent_letter(s):
    
    letters = [char.lower() for char in s if char.isalpha()]
    count = Counter(s)
    return count.most_common(1)[0]

s = "Hello, World!"
print(most_frequent_letter(s)) 