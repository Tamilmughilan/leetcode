
from collections import deque
def validPath(n,el,src,dst):
    
    if src == dst:
        return True

    q = deque()
    q.append(src)
    dist = 0
    visited = [False]*n
    visited[src] = True

    adj = [[] for _ in range(n)]

    for edge in el:
        #Undirected graph
        adj[edge[0]].append(edge[1])
        adj[edge[1]].append(edge[0])

    while q:
        level = len(q)

        for j in range(level):
            temp_src = q[0]
            for nbr in adj[temp_src]:
                if visited[nbr] == False:
                    if nbr == dst:
                        print(dst+1)
                        return True
                    q.append(nbr)
                    visited[nbr] = False
            q.popleft()
        dist += 1
    return False
    


n = 6
el = [[0,1],[0,2],[3,5],[5,4],[4,3]]
src = 0
dst = 5
print(validPath(n,el,src,dst))