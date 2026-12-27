
# DFS Using Stack

class Graph:
    def __init__(self, V):
        self.V = V
        self.adj = [[] for i in range(V)]
        self.names = [chr(65 + i) for i in range(V)]

    def add_edge(self, v, w):
        self.adj[self.names.index(v)].append(w)

    def dfs(self, start, goal):
        stack = [start]
        visited = []

        while stack:
            node = stack.pop()

            if node not in visited:
                visited.append(node)
                print("Visited:", node)

                if node == goal:
                    print("Goal Found:", goal)
                    print("DFS Traversal:", visited)
                    return

                index = self.names.index(node)

                for neighbour in self.adj[index][::-1]:
                    if neighbour not in visited:
                        stack.append(neighbour)

        print("Goal Not Found!")


g = Graph(14)

g.add_edge('A', 'B')
g.add_edge('A', 'F')
g.add_edge('A', 'H')
g.add_edge('A', 'J')

g.add_edge('B', 'C')
g.add_edge('B', 'D')

g.add_edge('C', 'E')
g.add_edge('C', 'G')

g.add_edge('H', 'I')

g.add_edge('J', 'K')
g.add_edge('J', 'L')
g.add_edge('J', 'M')

g.add_edge('M', 'N')

g.dfs('A', 'N')
