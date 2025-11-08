"""
SOAL 2: GRAPH TRAVERSAL - DFS DAN BFS

Deskripsi:
- Mencari path dari node 1 ke node 4 pada graf berarah
- Menggunakan 2 algoritma: DFS (Depth First Search) dan BFS (Breadth First Search)

Graf:
    Nodes: {1, 2, 3, 4, 5, 6}
    Edges: (1,5), (1,6), (1,3), (6,3), (6,4), (5,2), (3,4)

Perbedaan DFS vs BFS:
- DFS: Eksplorasi sedalam mungkin sebelum backtrack (menggunakan Stack/Rekursi)
- BFS: Eksplorasi level demi level (menggunakan Queue)
- BFS menjamin menemukan shortest path

Cara Menjalankan:
    python soal2_graph.py
"""

from collections import deque


class Graph:
    """
    Representasi Graf menggunakan Adjacency List
    """
    
    def __init__(self):
        """Inisialisasi graf kosong"""
        self.graph = {}
    
    def add_edge(self, u, v):
        """
        Menambahkan edge antara node u dan v (undirected)
        
        Args:
            u: node pertama
            v: node kedua
        """
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []
        
        # Undirected graph: tambahkan edge di kedua arah
        self.graph[u].append(v)
        self.graph[v].append(u)
    
    def dfs(self, start, end, verbose=True):
        """
        Depth First Search - mencari path dari start ke end
        
        Algoritma:
        1. Mulai dari node start
        2. Tandai node sebagai visited
        3. Jika node adalah target (end), return True
        4. Untuk setiap tetangga yang belum dikunjungi:
           - Rekursif lakukan DFS
        5. Jika tidak menemukan path, backtrack
        
        Args:
            start: node awal
            end: node tujuan
            verbose: print langkah-langkah (default: True)
        
        Returns:
            list: path dari start ke end, atau [] jika tidak ada path
        """
        visited = set()
        path = []
        steps = []
        
        def dfs_recursive(node, depth=0):
            visited.add(node)
            path.append(node)
            
            if verbose:
                indent = "  " * depth
                steps.append(f"{indent}→ Kunjungi node {node}")
            
            # Base case: jika sudah sampai tujuan
            if node == end:
                if verbose:
                    steps.append(f"{indent}  ✓ Target ditemukan!")
                return True
            
            # Rekursif untuk setiap tetangga
            neighbors = sorted(self.graph.get(node, []))
            if verbose and neighbors:
                steps.append(f"{indent}  Tetangga: {neighbors}")
            
            for neighbor in neighbors:
                if neighbor not in visited:
                    if dfs_recursive(neighbor, depth + 1):
                        return True
            
            # Backtrack jika tidak menemukan path
            if verbose:
                steps.append(f"{indent}← Backtrack dari node {node}")
            path.pop()
            return False
        
        if verbose:
            print("\n" + "="*60)
            print("DEPTH FIRST SEARCH (DFS)")
            print("="*60)
            print(f"\nMencari path dari node {start} ke node {end}...")
            print("\nProses DFS:")
        
        dfs_recursive(start)
        
        if verbose:
            for step in steps:
                print(step)
        
        return path if path and path[-1] == end else []
    
    def bfs(self, start, end, verbose=True):
        """
        Breadth First Search - mencari shortest path dari start ke end
        
        Algoritma:
        1. Inisialisasi queue dengan [start]
        2. Tandai start sebagai visited
        3. Selama queue tidak kosong:
           - Dequeue node
           - Jika node adalah target, return path
           - Untuk setiap tetangga yang belum dikunjungi:
             * Tandai sebagai visited
             * Enqueue dengan path yang diupdate
        
        Args:
            start: node awal
            end: node tujuan
            verbose: print langkah-langkah (default: True)
        
        Returns:
            list: shortest path dari start ke end, atau [] jika tidak ada path
        """
        if start == end:
            return [start]
        
        visited = {start}
        queue = deque([(start, [start])])
        steps = []
        level = 0
        
        if verbose:
            print("\n" + "="*60)
            print("BREADTH FIRST SEARCH (BFS)")
            print("="*60)
            print(f"\nMencari path dari node {start} ke node {end}...")
            print("\nProses BFS (level by level):")
            steps.append(f"\nLevel {level}: Queue = [{start}]")
        
        while queue:
            # Hitung berapa node di level ini
            level_size = len(queue)
            current_level_nodes = []
            
            for _ in range(level_size):
                node, path = queue.popleft()
                current_level_nodes.append(node)
                
                if verbose:
                    steps.append(f"  Proses node {node}, path saat ini: {' → '.join(map(str, path))}")
                
                # Eksplorasi tetangga
                neighbors = sorted(self.graph.get(node, []))
                
                for neighbor in neighbors:
                    if neighbor not in visited:
                        new_path = path + [neighbor]
                        
                        # Jika menemukan target
                        if neighbor == end:
                            if verbose:
                                steps.append(f"    ✓ Target {end} ditemukan!")
                                steps.append(f"    Path: {' → '.join(map(str, new_path))}")
                                for step in steps:
                                    print(step)
                            return new_path
                        
                        visited.add(neighbor)
                        queue.append((neighbor, new_path))
                        
                        if verbose:
                            steps.append(f"    Tambahkan node {neighbor} ke queue")
            
            level += 1
            if queue and verbose:
                next_nodes = [item[0] for item in queue]
                steps.append(f"\nLevel {level}: Queue = {next_nodes}")
        
        if verbose:
            for step in steps:
                print(step)
            print("\n✗ Path tidak ditemukan")
        
        return []
    
    def print_graph(self):
        """Menampilkan representasi adjacency list dari graf"""
        print("\nRepresentasi Graf (Adjacency List):")
        for node in sorted(self.graph.keys()):
            neighbors = sorted(self.graph[node])
            print(f"  Node {node}: {neighbors}")


def main():
    """Fungsi utama untuk menjalankan program"""
    
    print("="*60)
    print("SOAL 2: GRAPH TRAVERSAL - DFS DAN BFS")
    print("="*60)
    
    # ========================================
    # KONSTRUKSI GRAF
    # ========================================
    
    print("\nKonstruksi Graf dari Soal:")
    print("  Nodes: {1, 2, 3, 4, 5, 6}")
    
    g = Graph()
    
    # Edges berdasarkan gambar di soal
    edges = [
        (1, 5),
        (1, 6),
        (1, 3),
        (6, 3),
        (6, 4),
        (5, 2),
        (3, 4)
    ]
    
    print("\n  Edges:")
    for u, v in edges:
        g.add_edge(u, v)
        print(f"    {u} -- {v}")
    
    g.print_graph()
    
    # ========================================
    # DFS: Node 1 ke Node 4
    # ========================================
    
    dfs_path = g.dfs(start=1, end=4, verbose=True)
    
    print("\n" + "="*60)
    print("HASIL DFS")
    print("="*60)
    
    if dfs_path:
        print(f"\n✓ Path ditemukan: {' → '.join(map(str, dfs_path))}")
        print(f"  Jumlah edges: {len(dfs_path) - 1}")
        print(f"  Nodes yang dilalui: {len(dfs_path)}")
    else:
        print("\n✗ Path tidak ditemukan")
    
    # ========================================
    # BFS: Node 1 ke Node 4
    # ========================================
    
    bfs_path = g.bfs(start=1, end=4, verbose=True)
    
    print("\n" + "="*60)
    print("HASIL BFS")
    print("="*60)
    
    if bfs_path:
        print(f"\n✓ Path ditemukan: {' → '.join(map(str, bfs_path))}")
        print(f"  Jumlah edges: {len(bfs_path) - 1}")
        print(f"  Nodes yang dilalui: {len(bfs_path)}")
        print(f"\n  ⭐ BFS menjamin SHORTEST PATH!")
    else:
        print("\n✗ Path tidak ditemukan")
    
    # ========================================
    # PERBANDINGAN DFS vs BFS
    # ========================================
    
    print("\n" + "="*60)
    print("PERBANDINGAN DFS vs BFS")
    print("="*60)
    
    print(f"\nDFS Path: {' → '.join(map(str, dfs_path)) if dfs_path else 'None'}")
    print(f"BFS Path: {' → '.join(map(str, bfs_path)) if bfs_path else 'None'}")
    
    print("\nKarakteristik:")
    print("┌─────────────────────────┬─────────────────┬─────────────────┐")
    print("│ Aspek                   │ DFS             │ BFS             │")
    print("├─────────────────────────┼─────────────────┼─────────────────┤")
    print("│ Struktur Data           │ Stack/Rekursi   │ Queue           │")
    print("│ Strategi                │ Depth-first     │ Level-by-level  │")
    print("│ Shortest Path?          │ Tidak           │ Ya              │")
    print(f"│ Path Length (edges)     │ {len(dfs_path)-1 if dfs_path else 'N/A':<15} │ {len(bfs_path)-1 if bfs_path else 'N/A':<15} │")
    print("└─────────────────────────┴─────────────────┴─────────────────┘")
    
    print("\n" + "="*60)
    print("KESIMPULAN")
    print("="*60)
    print("\n✓ Kedua algoritma berhasil menemukan path dari node 1 ke 4")
    print(f"✓ DFS: Eksplorasi depth-first, path = {' → '.join(map(str, dfs_path))}")
    print(f"✓ BFS: Eksplorasi level-by-level, path = {' → '.join(map(str, bfs_path))}")
    
    if bfs_path and dfs_path:
        if len(bfs_path) <= len(dfs_path):
            print(f"✓ BFS menemukan shortest path dengan {len(bfs_path)-1} edges")
    
    print("="*60)


if __name__ == "__main__":
    main()