#graphmatrixrepresentation

class Graph:
    def __init__(self, vertex):
        self.mat = [[0] * vertex for i in range(vertex)]
        self.size = vertex

    def addEdge(self, src, dest):
        if (0<=src < self.size) and (0<=dest < self.size):
            #undirected
            self.mat[src][dest] = 1
            self.mat[dest][src] = 1     
        else:
            print("Invalid Edge")

    def printGraph(self):
        for row in self.mat:
            print(" ".join(map(str, row)))




    def dfs(self,src):
        visited = [False] * self.size
        stack = [src]
        while stack:
            v = stack.pop()

            if visited[v] == False:
                print(v, end = " -> ")
                visited[v] = True
            for i in range(self.size):
                if self.mat[v][i] == 1 and visited[i] == False:
                    stack.append(i)


g = Graph(6)
g.addEdge(0, 1)
g.addEdge(0, 2)
g.addEdge(2, 3)
g.addEdge(2, 4)
g.addEdge(3, 5)
g.addEdge(4, 5)


g.printGraph()

g.dfs(0)

#dfs


        