from collections import deque

class Graph:
    def __init__(self):
        self.adjacency_list = {}
    
    def add_edge(self, node, neighbors):
        """Menambahkan node dan tetangganya ke adjacency list"""
        self.adjacency_list[node] = neighbors
    
    def bfs(self, start_node):
        """Breadth-First Search (BFS)"""
        visited = []
        queue = deque([start_node])
        visited_set = {start_node}
        
        print(f"\n{'='*50}")
        print("BREADTH-FIRST SEARCH (BFS)")
        print(f"{'='*50}")
        print(f"Start node: {start_node}\n")
        
        step = 1
        while queue:
            current = queue.popleft()
            visited.append(current)
            
            print(f"Step {step}: Mengunjungi node {current}")
            print(f"  Queue sebelum: {list(queue)}")
            
            # Tambahkan tetangga yang belum dikunjungi
            neighbors = self.adjacency_list.get(current, [])
            for neighbor in neighbors:
                if neighbor not in visited_set:
                    queue.append(neighbor)
                    visited_set.add(neighbor)
            
            print(f"  Tetangga node {current}: {neighbors}")
            print(f"  Queue sesudah: {list(queue)}")
            print(f"  Visited: {visited}\n")
            step += 1
        
        return visited
    
    def dfs(self, start_node):
        """Depth-First Search (DFS)"""
        visited = []
        stack = [start_node]
        visited_set = set()
        
        print(f"\n{'='*50}")
        print("DEPTH-FIRST SEARCH (DFS)")
        print(f"{'='*50}")
        print(f"Start node: {start_node}\n")
        
        step = 1
        while stack:
            current = stack.pop()
            
            if current not in visited_set:
                visited.append(current)
                visited_set.add(current)
                
                print(f"Step {step}: Mengunjungi node {current}")
                print(f"  Stack sebelum: {stack}")
                
                # Tambahkan tetangga ke stack (dalam urutan terbalik agar sesuai urutan)
                neighbors = self.adjacency_list.get(current, [])
                for neighbor in reversed(neighbors):
                    if neighbor not in visited_set:
                        stack.append(neighbor)
                
                print(f"  Tetangga node {current}: {neighbors}")
                print(f"  Stack sesudah: {stack}")
                print(f"  Visited: {visited}\n")
                step += 1
        
        return visited
    
    def display_adjacency_list(self):
        """Menampilkan adjacency list"""
        print(f"\n{'='*50}")
        print("ADJACENCY LIST")
        print(f"{'='*50}")
        for node in sorted(self.adjacency_list.keys()):
            neighbors = self.adjacency_list[node]
            print(f"Adj ({node}): {neighbors}")


# Membuat graf sesuai dengan gambar
graph = Graph()

# Menambahkan edges sesuai adjacency list dari gambar
graph.add_edge(1, [3, 5])
graph.add_edge(2, [])
graph.add_edge(3, [1, 6])
graph.add_edge(4, [])
graph.add_edge(5, [2])
graph.add_edge(6, [4])

# Menampilkan adjacency list
graph.display_adjacency_list()

# Menjalankan BFS dari node 1
bfs_result = graph.bfs(1)

# Menjalankan DFS dari node 1
dfs_result = graph.dfs(1)

# Menampilkan hasil akhir
print(f"\n{'='*50}")
print("HASIL AKHIR")
print(f"{'='*50}")
print(f"BFS: {','.join(map(str, bfs_result))}")
print(f"DFS: {','.join(map(str, dfs_result))}")
print(f"{'='*50}\n")