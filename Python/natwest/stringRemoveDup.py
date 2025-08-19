def remove(s):
    seen = set()
    ptr = 0
    res = ''

    for char in s:

        if char not in seen:
            seen.add(char)
            print(char)
            res += char
        else:
            ptr += 1
    return res



s = 'programming'
res = remove(s)
print(res)