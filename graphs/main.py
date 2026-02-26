class Graph():
    def __init__(self, size):
        self.size = size
        self.adj = []
        for i in range(size):
            self.adj.append([])
        print(self.adj)

    def create_edge(self, x, y):
        self.adj[x].append(y)
        self.adj[y].append(x)
        print(self.adj)

    def bfs(self, source):
        result = []
        visited = [False] * self.size
        queue = []
        queue.append(source)
        visited[source] = True
        while len(queue) > 0:
            temp = queue.pop(0)
            result.append(temp)
            for node in self.adj[temp]:
                if visited[node] == False:
                    queue.append(node)
                    visited[node] = True
        return result
    
    def dfs_utility(self, source, visited, result):
        result.append(source)
        visited[source] = True
        for node in self.adj[source]:
            if visited[node] == False:
                self.dfs_utility(node, visited, result)

    def dfs(self, source):
        result = []
        visited = [False] * self.size
        self.dfs_utility(source, visited, result)
        return result


g1 = Graph(6)
g1.create_edge(0,1)
g1.create_edge(1,2)
g1.create_edge(2,4)
g1.create_edge(0,3)
g1.create_edge(3,4)
g1.create_edge(4,5)

print(g1.bfs(0))
print(g1.dfs(0))