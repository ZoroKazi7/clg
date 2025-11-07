    # Graph Representation: DFS (Matrix) + BFS (List)

class AdjMatrix:
    def __init__(self, n):
        self.n = n
        self.mat = [[0] * n for _ in range(n)]

    def add_edge(self, u, v):
        self.mat[u][v] = 1
        self.mat[v][u] = 1  # undirected

    def display(self, names):
        print("\nAdjacency Matrix:")
        col_width = max(len(name) for name in names) + 3  # dynamic spacing
        print(" " * (col_width - 1), end="")

        for name in names:
            print(f"{name:>{col_width}}", end="")
        print()

        for i in range(self.n):
            print(f"{names[i]:>{col_width-1}}", end=" ")
            for j in range(self.n):
                print(f"{self.mat[i][j]:>{col_width}}", end="")
            print()

class AdjList:
    def __init__(self):
        self.graph = {}

    def add_node(self, name):
        self.graph[name] = []

    def add_edge(self, src, dest):
        self.graph[src].append(dest)
        self.graph[dest].append(src)

    def display(self):
        print("\nAdjacency List:")
        for key, val in self.graph.items():
            print(f"{key:10} -> {' '.join(val)}")


class Graph:
    def __init__(self, n, e):
        self.nodes = n
        self.edges = e
        self.names = []
        self.matrix = AdjMatrix(n)
        self.adjlist = AdjList()

    def input_nodes(self):
        print(f"Enter names of {self.nodes} nodes:")
        for i in range(self.nodes):
            name = input(f"Node {i + 1}: ")
            self.names.append(name)
            self.adjlist.add_node(name)

    def input_edges(self):
        print(f"\nEnter {self.edges} edges (src dest):")
        for i in range(self.edges):
            src = input(f"Enter source for Edge {i + 1}: ")
            dest = input(f"Enter destination for Edge {i + 1}: ")
            if src in self.names and dest in self.names:
                u, v = self.names.index(src), self.names.index(dest)
                self.matrix.add_edge(u, v)
                self.adjlist.add_edge(src, dest)
            else:
                print("Invalid node name(s)! Skipping...")

    def dfs_matrix(self):
        start = input("\nEnter start node for DFS: ")
        if start not in self.names:
            print("Invalid start node!")
            return

        visited = [False] * self.nodes
        stack = [self.names.index(start)]
        visited[self.names.index(start)] = True

        print("\nDFS Traversal:", end=" ")
        while stack:
            curr = stack.pop()
            print(self.names[curr], end=" ")

            for i in range(self.nodes):
                if self.matrix.mat[curr][i] == 1 and not visited[i] and i not in stack:
                    stack.append(i)
                    visited[i] = True
        print()

    def bfs_list(self):
        start = input("\nEnter start node for BFS: ")
        if start not in self.adjlist.graph:
            print("Invalid start node!")
            return

        visited = [start]
        queue = [start]

        print("\nBFS Traversal:", end=" ")
        while queue:
            curr = queue.pop(0)
            print(curr, end=" ")

            for neighbor in self.adjlist.graph[curr]:
                if neighbor not in visited and neighbor not in queue:
                    queue.append(neighbor)
                    visited.append(neighbor)
        print()

    def display_matrix(self):
        self.matrix.display(self.names)

    def display_list(self):
        self.adjlist.display()


# ================================================
# Main Menu
# ================================================
def main():
    n = int(input("Enter number of nodes: "))
    e = int(input("Enter number of edges: "))

    g = Graph(n, e)
    g.input_nodes()
    g.input_edges()

    while True:
        print("\n===== GRAPH MENU =====")
        print("1. Display adjacency matrix")
        print("2. Display adjacency list")
        print("3. Perform DFS (using matrix)")
        print("4. Perform BFS (using list)")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            g.display_matrix()
        elif choice == '2':
            g.display_list()
        elif choice == '3':
            g.dfs_matrix()
        elif choice == '4':
            g.bfs_list()
        elif choice == '5':
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
