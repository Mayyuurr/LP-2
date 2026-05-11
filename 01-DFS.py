def dfs_recursive(graph, node, visited=None):
    # Initialize the visited set on the first call
    if visited is None:
        visited = set()

    # 1. Mark the current node as visited
    visited.add(node)
    print(f"Visited: {node}")

    # 2. Recur for all neighbors not yet visited
    if node in graph:
        for neighbor in graph[node]:
            if neighbor not in visited:
                # 3. Recursive call (Goes deep into the branch)
                dfs_recursive(graph, neighbor, visited)
    
    return visited

# --- User Driven Setup ---
def main():
    graph = {}
    print("--- Recursive DFS Implementation ---")
    print("Enter edges (e.g., A B). Type 'done' to finish.")
    
    num=int(input("Enter the number of nodes:"))
    for i in range(num):
        edge_input = input("Enter edge: ").strip().upper()
        try:
            u, v = edge_input.split()
            # Undirected Graph: Add edge in both directions
            if u not in graph: graph[u] = []
            if v not in graph: graph[v] = []
            graph[u].append(v)
            graph[v].append(u)
        except ValueError:
            print("Invalid input. Enter two nodes separated by a space.")

    if not graph:
        print("Graph is empty.")
        return

    start_node = input("\nEnter start node: ").strip().upper()
    if start_node in graph:
        print(f"\nDFS Traversal :")
        dfs_recursive(graph, start_node)
    else:
        print("Start node not found in graph.")


if __name__ == "__main__":
    main()