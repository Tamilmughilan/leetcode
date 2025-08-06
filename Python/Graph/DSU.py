n = 11
components = n
parent = [i for i in range(n)]

edges = [[1,2],[2,3],[3,4],[3,5],[6,5],[2,6],[7,9],[7,8],[8,10]]
def getSuperParent(a):
    if parent[a] == a:
        return a
    return getSuperParent(parent[a])

for edge in edges:
    sp_a = getSuperParent(edge[0])
    sp_b = getSuperParent(edge[1])
    print(edge,sp_a,sp_b)
    if sp_a == sp_b:
        continue
    else:
        parent[sp_a] = sp_b
        components -= 1
    print(parent)

print(components)