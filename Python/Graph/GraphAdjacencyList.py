n = 8
E = [[0,1],[1,2],[0,3],[3,4],[3,6],[3,7],[4,2],[4,5],[5,2]]

# Build the adjacency list
adj_list = [[] for i in range(n)]
for edge in E:
    adj_list[edge[0]].append(edge[1])

print("Adjacency List:")
print(adj_list)

# DFS setup
ans = []
visited = [False] * n

def dfs(src, adj_list):
    ans.append(src)
    visited[src] = True
    # Only move to unvisited neighbors
    for nbr in adj_list[src]:
        if not visited[nbr]:
            dfs(nbr, adj_list)

# Call DFS for all disconnected components
for i in range(n):
    if not visited[i]:
        dfs(i, adj_list)

print("DFS Traversal:")
print(ans)
