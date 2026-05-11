edges = []
vertices = set() # Use a set to avoid duplicate vertex names

num = int(input("Enter no of EDGES: "))
for i in range(num):
    print(f"\nEdge {i+1}:")
    v1 = input("  Enter v1: ")
    v2 = input("  Enter v2: ")
    weight = int(input("  Enter weight: ")) # Convert to INT for correct sorting

    edges.append((weight, v1, v2))
    vertices.add(v1) # Automatically collect unique vertices
    vertices.add(v2)

# Sort edges based on weight (the first element in the tuple)
edges.sort()

parent = {v: v for v in vertices}

def find(vertex):
    if parent[vertex] == vertex:
        return vertex
    # Path Compression (Optional but better)
    parent[vertex] = find(parent[vertex])
    return parent[vertex]

def union(v1, v2):
    root1 = find(v1)
    root2 = find(v2)
    if root1 != root2:
        parent[root2] = root1

print("\n--- Minimum Spanning Tree ---")
total_weight = 0
for edge in edges:
    weight, v1, v2 = edge
    if find(v1) != find(v2):
        union(v1, v2)
        print(f"{v1} - {v2} = {weight}")
        total_weight += weight

print(f"Total MST Weight: {total_weight}")