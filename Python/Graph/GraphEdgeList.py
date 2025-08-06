n = 8 
edge_list = [[0,1],[1,2],[0,3],[3,4],[3,6],[3,7],[4,2],[4,5],[5,2]]

ans = []

visited = [False]*n

def dfs(src,edge_list):
    ans.append(src)
    visited[src] = True

    for edge in edge_list:
        if edge[0] == src and visited[edge[1]] == False:
            dfs(edge[1], edge_list)

#Ensure **every component** is visited, even if there are disconnected nodes.

for i in range(n):
    if visited[i] == False:
        dfs(i,edge_list)

print(ans)
