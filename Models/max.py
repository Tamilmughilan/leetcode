class graph:
    def __init__(self,graph):
        self.graph = graph
        self.row = len(self.graph)

    def BFS(self,source,sink,parent):
        queue = []
        visited = [False]*(self.row)
        queue.append(source)
        visited[source] = True

        while source:
            u = queue.pop()
            for ind,val in enumerate(self.graph[u]):
                if visited[ind] == False and val>0:
                    queue.append(ind)
                    visited[ind] = True
                    parent[ind] = u
                    if ind == sink:
                        return True
                    
        return False
    
    def FordFulkerson(self,source,sink):
        parent = [-1]*(self.row)
        max_flow = 0

        while self.BFS(source,sink,parent):
            path_flow = float("inf")
            s= sink

            while (s!=source):
                path_flow = min(path_flow,self.graph[parent[s]][s])
                s = parent[s]
            max_flow+=path_flow

            v = sink
            while(v!=source):
                u = parent[v]
                self.graph[u][v] -= path_flow
                self.graph[v][u] += path_flow
                v = parent[v]
        
        return max_flow
