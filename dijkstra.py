import heapq

# --- 1. SINGLE-SOURCE SHORTEST PATH (DIJKSTRA'S) ---
def dijkstra(graph, start):
    """
    Greedily visits the nearest unvisited node to find the 
    shortest path from the start node to all others.
    """
    # distances[node] = shortest distance from start
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    
    # Priority queue stores (distance, node)
    pq = [(0, start)]

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        # If we found a longer path already, skip it
        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            # Greedy Choice: If a shorter path is found, update and explore
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    
    return distances

if __name__ == "__main__":
    # --- SSSP Demonstration ---
    print("=== Dijkstra's Single-Source Shortest Path ===")
    example_graph = {
        'A': {'B': 1, 'C': 4},
        'B': {'A': 1, 'C': 2, 'D': 5},
        'C': {'A': 4, 'B': 2, 'D': 1},
        'D': {'B': 5, 'C': 1}
    }
    shortest_paths = dijkstra(example_graph, 'A')
    print(f"Shortest distances from A: {shortest_paths}\n")
