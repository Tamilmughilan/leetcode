n = 8 
edge_list = [[0,1],[1,2],[0,3],[3,4],[3,6],[3,7],[4,2],[4,5],[5,2]]

adj = [[] for i in range(n)]

for edge in edge_list:
    adj[edge[0].append(edge[1])]