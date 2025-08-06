n = 8
el = [[0, 1], [1, 2], [0, 3], [3, 4], [3, 6], [3, 7], [4, 2], [4, 5], [5, 2]]
matrix = [[0]*n for _ in range(n)]
adj = [[] for _ in range(n)]

#Edge list -> Adjacency Matrix
for edge in el:
    matrix[edge[0]][edge[1]] = 1

#Edge list -> Adjacency List
for edge in el:
    adj[edge[0]].append(edge[1])


visited = [False]*n
ans = []

def dfs(src, matrix):
    ans.append(src)
    visited[src] = True

    for j in range(n):
        if matrix[src][j] == 1 and visited[j] == False:
            dfs(j,matrix) 

ans2 = []
visited2 = [False]*n
def dfs2(src,adj):
    ans2.append(src)
    visited2[src] = True

    for nbr in adj[src]:
        if not visited2[nbr]:
            dfs(nbr,adj)

def dfs_iter(src,adj):
    stk = []
    vis = [False]*n
    vis[src] = True
    stk.append(src)
    ans.append(src)

    while stk:
        node = stk[-1]
        added = False
        for nbr in adj[node]:
            if vis[nbr] == False:
                stk.append(nbr)
                ans.append(nbr)
                vis[nbr] = True
                added = True
                break
        if added == False:
            stk.pop()
    
dfs_iter(0,adj)
'''
for i in range(n):
    if visited[i] == False:
        dfs(i,matrix)'''
'''
for i in range(n):
    if not visited2[i]:
        dfs2(i,adj)
        print(i)'''

print(ans)
print(ans2)