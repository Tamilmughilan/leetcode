def kswaps(digits,k):

    dig = list(digits)
    print(dig)
    n = len(dig)

    for i in range(n):

        max_ele = dig[i]
        max_pos = i
        for j in range(i+1, min(i+k+1,n)):
            if dig[j] > max_ele:
                max_ele = dig[j]
                max_pos = j
            
            while max_pos > i and k > 0:
                dig[max_pos],dig[max_pos-1] = dig[max_pos-1],dig[max_pos]
                max_pos -= 1
                k -= 1
    return dig

digits = "2465"
k = 3
print(kswaps(digits,k))