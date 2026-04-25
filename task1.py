# Task 1 - BFS and DFS on Trees and Graphs

from collections import deque

# Graph definition

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# Graph :
#
#        A
#       / \
#      B   C
#     / \   \
#    D   E - F

# BFS Function

def bfs(graph, start):
    visited = []
    queue = deque()

    queue.append(start)
    visited.append(start)

    print("BFS Traversal starting from node:", start)

    while queue:
        node = queue.popleft()
        print(node, end=" -> ")

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)

    print("END")
    return visited


# -----------------------------------------------
# DFS Function

def dfs(graph, start, visited=None):
    if visited is None:
        visited = []
        print("DFS Traversal starting from node:", start)

    visited.append(start)
    print(start, end=" -> ")

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

    return visited



# Running BFS and DFS


print("=" * 40)
bfs_result = bfs(graph, 'A')
print("BFS visited order:", bfs_result)

print()
print("-" * 40)
dfs_result = dfs(graph, 'A')
print()
print("DFS visited order:", dfs_result)

print()
print("-" * 40)
print("Difference:")
print("BFS explores level by level (neighbors first)")
print("DFS explores as deep as possible before backtracking")