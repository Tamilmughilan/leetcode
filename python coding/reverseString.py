def reverse_words(s):
    spt = s.split()[::-1]
    print(spt)
    print(' '.join(spt))
    lst = [1,2,3,4]
    print(lst)
    print(lst[::-1])
    return ' '.join(s.split())

s = "Hello world this is Python"
print(reverse_words(s))