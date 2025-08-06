n = 8 
edge_list = [[0,1],[1,2],[0,3],[3,4],[3,6],[3,7],[4,2],[4,5],[5,2]]

ans = []
matrix = [[0]*n]*n
visited = [False]*n

for edge in edge_list:
    matrix[edge[0]][edge[1]] = 1

def dfs(src,edge_list):
    ans.append(src)
    visited[src] = True

    for j in range(n):
        if matrix[src][j] == 1 and visited[j] == False:
            dfs(j,matrix)


#Ensure **every component** is visited, even if there are disconnected nodes.

for i in range(n):
    if visited[i] == False:
        dfs(i,matrix)

print(ans)


