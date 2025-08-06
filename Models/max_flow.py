class Graph:
    def __init__(self,graph):
        self.graph = graph
        self.row = len(graph)

    def BFS(self,s,t,parent):
        queue = []
        visited = [False]*(self.row)
        queue.append(s)
        visited[s] = True

        while queue:
            u = queue.pop()
            for ind,val in enumerate(self.graph[u]):
                if visited[ind] == False and val>0:
                    queue.append(ind)
                    visited[ind] = True
                    parent[ind] = u
                    if ind == t:
                        return True
        return False

    def FordFulkerson(self,source,sink):
        parent = [-1]*(self.row)
        max_flow = 0

        while self.BFS(source,sink,parent):
            path_flow = float("inf")
            s = sink

            while (s!=source):
                path_flow = min(path_flow,self.graph[parent[s]][s])
                s = parent[s]

            max_flow+=path_flow

            v = sink

            while (v!=source):
                u = parent[v]
                self.graph[u][v] -= path_flow
                self.graph[v][u] += path_flow
                v = parent[v]
        return max_flow


if __name__=='__main__':


    graph_1 = [[0, 16, 13, 0, 0, 0],
            [0, 0, 10, 12, 0, 0],
            [0, 4, 0, 0, 14, 0],
            [0, 0, 9, 0, 0, 20],
            [0, 0, 0, 7, 0, 4],
            [0, 0, 0, 0, 0, 0]]

    graph_2 = [[0, 16, 13, 0, 0, 0],
            [0, 0, 10, 12, 0, 0],
            [0, 0, 0, 9, 14, 0],
            [0, 0, 9, 0, 0, 24],
            [0, 10, 0, 7, 0, 4],
            [0, 0, 0, 0, 0, 0]]

    g1 = Graph(graph_1)
    g2 = Graph(graph_2)


    source = 0
    sink = 5
    print("The maximum flow acheived by the graph is {}".format(g1.FordFulkerson(source,sink)))
    print("The maximum flow acheived by the graph is {}".format(g2.FordFulkerson(source,sink)))




