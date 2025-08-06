from typing import List
import heapq
class Solution:
    
    #Function to find sum of weights of edges of the Minimum Spanning Tree.
    def spanningTree(self, V: int, adj: List[List[int]]) -> int:
        #code here
        visited = [False]*V
        mst_edges = []
        mst_wt = 0
        #wt, source, parent
        heap = [(0,0,-1)]
        while heap:
            wt,node,parent = heapq.heappop(heap)
            if visited[node] == False:
                
                visited[node]= True
                if parent != -1:
                    mst_edges.append([node,parent])
                    mst_wt += wt
                for nbr,edge_wt in adj[node]:
                    if visited[nbr] == False:
                        heapq.heappush(heap,(edge_wt,nbr,node))
        
        return mst_wt
                
                
                