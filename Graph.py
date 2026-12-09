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



g = Graph(5)
g.addEdge(0, 1)
g.addEdge(0, 4)
g.addEdge(1, 2)


g.printGraph()