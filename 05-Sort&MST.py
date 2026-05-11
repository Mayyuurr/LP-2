import sys

# --- 1. GREEDY SELECTION SORT ---
def selection_sort(arr):
    """Greedily picks the minimum element from the unsorted part."""
    n = len(arr)
    temp_arr = arr[:]  # Work on a copy
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if temp_arr[j] < temp_arr[min_idx]:
                min_idx = j
        temp_arr[i], temp_arr[min_idx] = temp_arr[min_idx], temp_arr[i]
    return temp_arr

# --- 2. GREEDY MINIMUM SPANNING TREE (PRIM'S) ---
def prim_mst(graph):
    """Greedily picks the shortest edge connecting the tree to a new vertex."""
    V = len(graph)
    key = [sys.maxsize] * V
    parent = [None] * V
    mst_set = [False] * V
    key[0] = 0 

    for _ in range(V):
        # Pick the minimum distance vertex not yet in MST
        u = -1
        min_val = sys.maxsize
        for v in range(V):
            if not mst_set[v] and key[v] < min_val:
                min_val = key[v]
                u = v
        
        if u == -1: break # Graph is disconnected
        mst_set[u] = True

        for v in range(V):
            if 0 < graph[u][v] < key[v] and not mst_set[v]:
                key[v] = graph[u][v]
                parent[v] = u
    
    return parent

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    print("=== Greedy Selection Sort ===")
    numbers = [29, 10, 14, 37, 13]
    print(f"Original: {numbers}")
    print(f"Sorted:   {selection_sort(numbers)}\n")

    print("=== Greedy Minimum Spanning Tree (Prim's) ===")
    # Matrix representation (0 = no edge)
    adj_matrix = [
        [0, 2, 0, 6, 0],
        [2, 0, 3, 8, 5],
        [0, 3, 0, 0, 7],
        [6, 8, 0, 0, 9],
        [0, 5, 7, 9, 0]
    ]
    
    mst_parents = prim_mst(adj_matrix)
    print("Edges in MST:")
    for i in range(1, len(adj_matrix)):
        print(f"Edge: {mst_parents[i]} - {i} | Weight: {adj_matrix[i][mst_parents[i]]}")