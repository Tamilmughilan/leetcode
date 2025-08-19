def restore(subs,k):
    arr = subs[0][:]

    for sub in subs[1:]:
        if arr[-(k-1):] == sub[:k-1]:
            arr.append(sub[-1])
    return arr

subs = [[1,2], [2,3], [3,4], [4,5]]
k = 2
print(restore(subs,k))