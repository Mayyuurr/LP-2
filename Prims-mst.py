import heapq

def prim_mst(graph, start_node):
    mst = []
    visited = set()
    # min_heap stores: (weight, current_node, parent_node)
    min_heap = [(0, start_node, None)]
    total_cost = 0

    while min_heap:
        weight, u, parent = heapq.heappop(min_heap)

        # If node is already in MST, skip it
        if u in visited:
            continue

        # Add to MST
        visited.add(u)
        total_cost += weight
        if parent is not None:
            mst.append((parent, u, weight))

        # Explore neighbors
        for neighbor, edge_weight in graph[u]:
            if neighbor not in visited:
                heapq.heappush(min_heap, (edge_weight, neighbor, u))
                
    return mst, total_cost

def main():
    graph = {}
    print("Enter edges as: Node1 Node2 Weight (e.g., A B 2, B C 3, A C 1)")

    num=int(input("Enter the number of edges: "))
    for i in range(num):
        entry = input("Edge: ").strip().upper()
        try:
            u, v, w = entry.split()
            w = int(w)
            
            # Add to adjacency list (undirected)
            if u not in graph: graph[u] = []
            if v not in graph: graph[v] = []
            graph[u].append((v, w))
            graph[v].append((u, w))
        except ValueError:
            print("Invalid format! Use: Node1 Node2 Weight")

    if not graph:
        print("No graph data provided.")
        return

    start_node = input("\nEnter starting node: ").strip().upper()
    
    if start_node in graph:
        mst_edges, total_cost = prim_mst(graph, start_node)
        
        for u, v, w in mst_edges:
            print(f"Edge: {u} - {v} | Weight: {w}")
        print(f"Total Minimum Cost: {total_cost}")
    else:
        print("Starting node not found.")

if __name__ == "__main__":
    main()