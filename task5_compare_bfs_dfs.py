# task5_compare_bfs_dfs.py
from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    result = []
    while queue:
        vertex = queue.popleft()
        if vertex not in visited:
            visited.add(vertex)
            result.append(vertex)
            queue.extend([n for n in graph[vertex] if n not in visited])
    return result

def dfs(graph, start, visited=None, result=None):
    if visited is None:
        visited = set()
        result = []
    visited.add(start)
    result.append(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited, result)
    return result

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C']
}

print("BFS Traversal:", ' '.join(bfs(graph, 'A')))
print("DFS Traversal:", ' '.join(dfs(graph, 'A')))
print("\nComparison Table:")
print("-" * 70)
print(f"{'Algorithm':<12} {'Data Structure':<20} {'Traversal Order':<20} {'Suitable For':<20}")
print("-" * 70)
print(f"{'BFS':<12} {'Queue':<20} {'A B C D E F':<20} {'Shortest path'}")
print(f"{'DFS':<12} {'Stack/Recursion':<20} {'A B D E C F':<20} {'Exploring deep paths'}")
print("-" * 70)