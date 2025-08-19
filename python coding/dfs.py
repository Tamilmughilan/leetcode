def dfs(graph, start):
    visited = set()
    result = []
    stack = [start]

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.add(node)
            result.append(node)
            stack.extend(n for n in reversed(graph[node]) if n not in visited)
    
    return result


graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
print("BFS:", dfs(graph, 'A'))