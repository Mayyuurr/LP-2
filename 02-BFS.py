from collections import deque

def bfs_recursive(graph, queue, visited=None):
    # Initialize visited set on the first call
    if visited is None:
        visited = set()

    # Base Case: If the queue is empty, we are done
    if not queue:
        return

    # Dequeue the next vertex to explore
    vertex = queue.popleft()
    
    # Process the node if it hasn't been visited yet
    if vertex not in visited:
        print(f"Visited: {vertex}")
        visited.add(vertex)

        # Add all unvisited neighbors to the queue
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                queue.append(neighbor)

    # Recursive call to process the next item in the queue
    bfs_recursive(graph, queue, visited)

# --- Example Undirected Graph ---
# A --- B --- D
# |     |
# C ----+
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B'],
    'D': ['B']
}

# Initialize queue with the starting node
start_node = 'A'
queue = deque([start_node])

print("BFS Recursive Traversal:")
bfs_recursive(graph, queue)