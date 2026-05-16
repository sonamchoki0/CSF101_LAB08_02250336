# task1_graph_adjacency_list.py
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'E'],
    'D': ['B'],
    'E': ['B', 'C']
}

print("Graph Representation:")
for node, neighbors in graph.items():
    print(f"{node} -> {neighbors}")