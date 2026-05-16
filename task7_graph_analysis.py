# task7_graph_analysis.py
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C']
}

vertices = len(graph)
edges = sum(len(neighbors) for neighbors in graph.values()) // 2

print(f"Number of vertices: {vertices}")
print(f"Number of edges: {edges}")
print("\nDegree of each vertex:")
for vertex, neighbors in graph.items():
    print(f"  {vertex}: {len(neighbors)}")

# Check if connected
visited = set()
def dfs_check(v):
    visited.add(v)
    for neighbor in graph[v]:
        if neighbor not in visited:
            dfs_check(neighbor)

dfs_check('A')
is_connected = len(visited) == vertices
print(f"\nThe graph is {'connected' if is_connected else 'not connected'}.")
print("The graph is undirected.")