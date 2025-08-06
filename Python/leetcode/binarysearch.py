
def binary_seach(lst,target):
    lst.sort()
    print(lst)
    l , r = 0, len(lst)-1

    while l <= r:
        m = l + (r-l)//2
        if lst[m]>target:
            r = m-1
        elif lst[m]<target:
            l = m+1
        else:
            return m
    return -1



lst = [3,2,1,34,12,43,12,42]

print(binary_seach(lst,43))