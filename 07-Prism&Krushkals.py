import heapq

# --- 1. PRIM'S ALGORITHM (Vertex-Based) ---
def prim_mst(graph, start_node=0):
    """Greedily expands the tree from a starting vertex."""
    num_vertices = len(graph)
    mst_edges = []
    visited = [False] * num_vertices
    # Priority Queue stores: (weight, u, v) where u is source and v is target
    min_heap = [(0, None, start_node)]
    total_weight = 0

    while min_heap and len(mst_edges) < num_vertices:
        weight, u, v = heapq.heappop(min_heap)

        if visited[v]:
            continue

        visited[v] = True
        total_weight += weight
        if u is not None:
            mst_edges.append((u, v, weight))

        # Check neighbors
        for neighbor, edge_weight in enumerate(graph[v]):
            if edge_weight > 0 and not visited[neighbor]:
                heapq.heappush(min_heap, (edge_weight, v, neighbor))

    return mst_edges, total_weight


# --- 2. KRUSKAL'S ALGORITHM (Edge-Based) ---
class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, i):
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i]) # Path compression
        return self.parent[i]

    def union(self, i, j):
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            self.parent[root_i] = root_j
            return True
        return False

def kruskal_mst(num_vertices, edges):
    """Greedily picks the smallest edges in the entire graph."""
    # edges format: (weight, u, v)
    # Greedy choice: Sort all edges by weight
    edges.sort()
    
    ds = DisjointSet(num_vertices)
    mst_edges = []
    total_weight = 0

    for weight, u, v in edges:
        # If adding the edge doesn't form a cycle
        if ds.union(u, v):
            mst_edges.append((u, v, weight))
            total_weight += weight

    return mst_edges, total_weight


# --- MAIN EXECUTION ---
if __name__ == "__main__":
    # Adjacency Matrix for Prim's
    adj_matrix = [
        [0, 2, 0, 6, 0],
        [2, 0, 3, 8, 5],
        [0, 3, 0, 0, 7],
        [6, 8, 0, 0, 9],
        [0, 5, 7, 9, 0]
    ]

    # Edge List for Kruskal's (converted from matrix)
    edge_list = [
        (2, 0, 1), (6, 0, 3), (3, 1, 2), 
        (8, 1, 3), (5, 1, 4), (7, 2, 4), (9, 3, 4)
    ]

    print("=== Prim's Algorithm ===")
    p_edges, p_weight = prim_mst(adj_matrix)
    for u, v, w in p_edges:
        print(f"Edge {u}-{v} Weight: {w}")
    print(f"Total Prim Weight: {p_weight}\n")

    print("=== Kruskal's Algorithm ===")
    k_edges, k_weight = kruskal_mst(5, edge_list)
    for u, v, w in k_edges:
        print(f"Edge {u}-{v} Weight: {w}")
    print(f"Total Kruskal Weight: {k_weight}")