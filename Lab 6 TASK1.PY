class Graph:
    def __init__(self, V):
        self.V = V
        self.adj = [[] for i in range(V)]

    def add_edge(self, v, w):
        self.adj[v].append(w)

    def dfs_util(self, v, visited):
        visited[v] = True
        print(v, end=" ")

        for neighbour in self.adj[v]:
            if visited[neighbour] == False:
                self.dfs_util(neighbour, visited)

    def dfs(self, v):
        visited = [False] * self.V
        self.dfs_util(v, visited)


g = Graph(4)

g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 2)
g.add_edge(2, 0)
g.add_edge(2, 3)
g.add_edge(3, 3)

print("DFS Traversal starting from vertex 1:")
g.dfs(1)