class Graph:
    def __init__(self):
        self.vertices = {}
        self.edges = []
        self.directed = False

    def addVertex(self,val):
        if val not in self.vertices:
            self.vertices[val] = []

    def addEdge(self,u,v):
        if u not in self.vertices:
            self.vertices[u] = v
        else:
            self.vertices[u].append(v)
        if self.directed == False:
            if v not in self.vertices:
                self.vertices[v] = u
            else:
                self.vertices[v].append(u)

            self.edges.append((u,v))
        self.edges.append((u,v))

    
    def BFS(self,source):
        visited = []
        q = []

        if source not in self.vertices:
            print("Not found")
            return
        
        if self.vertices[source] == []:
            print("Isolated")
            return
        
        q.append(source)
        while len(q) != 0:
            x = q.pop(0)
            if x not in visited:
                visited.append(x)

                for i in self.vertices[x]:
                    q.append(i)

            else:
                continue
        return visited
    
    def DFSUtil(self,source,visited):
        visited.append(source)
        for neighbour in self.vertices[source]:
            if neighbour not in visited:
                self.DFSUtil(neighbour,visited)

    def DFS(self,source):
        visited = []
        self.DFSUtil(source,visited)
        return visited
    
    def DLS(self,source,target,maxDepth,path):
        if source == target:
            return True
        
        if maxDepth<=0:
            return False
        
        for i in self.vertices[source]:
            if(self.DLS(i,target,maxDepth-1,path)):
                path.append(i)
                return True
        
        return False

    def IDDFS(self,source,target,maxDepth):
        path = []

        for i in range(maxDepth):
            if (self.DLS(source,target,i,path)):
                path.append(source)
                path = path[::-1]
                print(path)
                return True
        return False
    
if __name__ == "__main__":
    g = Graph()
    g.addEdge('a','c')
    g.addEdge('b','e')
    g.addEdge('e','d')
    g.addEdge('c','e')
    g.addEdge('f','d')
    g.addEdge('a','f')
    g.addEdge('b','f')

    print("Iterative Deepening")
    g.IDDFS('e','f',5)
    print("DFS")
    print(g.DFS('c'))
    print("BFS")
    print(g.BFS('a'))

