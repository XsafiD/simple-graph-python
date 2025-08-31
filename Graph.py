class Graph:
    def __init__(self, directed=False):
        self.graph = {}  # pakai dictionary dalamnya
        self.directed = directed  # biar bisa support directed/undirected

    def add_node(self, node):
        if node not in self.graph:
            self.graph[node] = []

    def add_edge(self, u, v):
        self.add_node(u)
        self.add_node(v)
        self.graph[u].append(v)
        if not self.directed:
            self.graph[v].append(u)

    def remove_edge(self, u, v):
        if u in self.graph and v in self.graph[u]:
            self.graph[u].remove(v)
        if not self.directed and v in self.graph and u in self.graph[v]:
            self.graph[v].remove(u)

    def show(self):
        for node in self.graph:
            print(f"{node} --> {self.graph[node]}")

    def dfs(self, start, visited=None):
        if visited is None:
            visited = set()
        visited.add(start)
        print(start, end=" ")
        for neighbor in self.graph.get(start, []):
            if neighbor not in visited:
                self.dfs(neighbor, visited)

    def bfs(self, start):
        from collections import deque

        visited = set()
        queue = deque([start])
        visited.add(start)
        while queue:
            node = queue.popleft()
            print(node, end=" ")
            for neighbor in self.graph.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)


g = Graph(directed=False)
g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("C", "E")
g.add_edge("E", "F")

print("Isi Graph:")
g.show()

print("\nDFS dari A:")
g.dfs("A")

print("\n\nBFS dari A:")
g.bfs("A")
