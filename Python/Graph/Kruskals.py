n = 9

parent = [i for i in range(n)]
mst_edges = []
mst_weight = 0
#[wt,u,v]
edges = [
    [1, 1, 2],
    [1, 2, 5],
    [9, 3, 4],
    [10, 2, 3],
    [2, 4, 8],
    [1, 5, 6],
    [2, 4, 7],
    [1, 3, 6],
    [4, 6, 7]
]

#sort these weights
edges.sort()

#i have to recurse back to my parent to get super parent
#how to find sp directly insted of recursion

#PATH COMPRESSION => Kills almost every recursion call for the nodes in my current path

def getSuperParent(a):
    if parent[a] == a:
        return a
    #update the parent of my parent while i go back
    parent[a] = getSuperParent(parent[a])
    return parent[a]

for edge in edges:
    wt,u,v = edge
    sp_a = getSuperParent(u)
    sp_b = getSuperParent(v)
   
    if sp_a == sp_b:
        continue
    else:
        parent[sp_a] = sp_b
        #add this edge to mst
        mst_weight += wt
        mst_edges.append((u,v,wt))
       
  

print(mst_weight)
print(mst_edges)