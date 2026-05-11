import heapq

# --- 1. KRUSKAL'S ALGORITHM ---
class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n))
    
    def find(self, i):
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            self.parent[root_i] = root_j
            return True
        return False

def kruskal_mst(vertices, edges):
    """Greedily picks the smallest edges globally."""
    # edges: list of (weight, u, v)
    edges.sort()  # The Greedy step: Sort by weight
    
    ds = DisjointSet(vertices)
    mst = []
    total_cost = 0
    
    for weight, u, v in edges:
        if ds.union(u, v):
            mst.append((u, v, weight))
            total_cost += weight
            
    return mst, total_cost

# --- 2. DIJKSTRA/PRIM-STYLE MST ALGORITHM ---
def dijkstra_prim_mst(graph, start_node=0):
    """Greedily picks the nearest vertex to the current tree."""
    num_v = len(graph)
    visited = [False] * num_v
    min_heap = [(0, start_node, -1)] # (weight, current_node, parent)
    mst = []
    total_cost = 0
    
    while min_heap:
        weight, u, p = heapq.heappop(min_heap)
        
        if visited[u]:
            continue
            
        visited[u] = True
        total_cost += weight
        if p != -1:
            mst.append((p, u, weight))
            
        for v, edge_weight in graph[u]:
            if not visited[v]:
                heapq.heappush(min_heap, (edge_weight, v, u))
                
    return mst, total_cost

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    # Graph data: 4 vertices (0, 1, 2, 3)
    # Edge format for Kruskal: (weight, u, v)
    k_edges = [
        (1, 0, 1), (3, 0, 2), (3, 1, 2), (5, 1, 3), (1, 2, 3)
    ]
    
    # Adjacency list for Dijkstra-style (Prim)
    # Format: { node: [(neighbor, weight), ...] }
    p_graph = {
        0: [(1, 1), (2, 3)],
        1: [(0, 1), (2, 3), (3, 5)],
        2: [(0, 3), (1, 3), (3, 1)],
        3: [(1, 5), (2, 1)]
    }

    print("=== Kruskal's MST (Global Greedy) ===")
    k_mst, k_total = kruskal_mst(4, k_edges)
    for u, v, w in k_mst:
        print(f"Edge {u}-{v} (Weight {w})")
    print(f"Total Cost: {k_total}\n")

    print("=== Dijkstra-style Prim MST (Local Greedy) ===")
    p_mst, p_total = dijkstra_prim_mst(p_graph)
    for u, v, w in p_mst:
        print(f"Edge {u}-{v} (Weight {w})")
    print(f"Total Cost: {p_total}")