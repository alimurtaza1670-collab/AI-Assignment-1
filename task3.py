# Task 3 - Shortest Path from Islamabad to Karachi using BFS
# BCS Assignment - Data Structures

from collections import deque

# -----------------------------------------------
# City Graph (from assignment)
# -----------------------------------------------

graph = {
    'Islamabad': ['Rawalpindi', 'Lahore', 'Peshawar'],
    'Rawalpindi': ['Islamabad', 'Peshawar', 'Quetta'],
    'Peshawar':   ['Islamabad', 'Rawalpindi', 'Quetta'],
    'Lahore':     ['Islamabad', 'Multan', 'Quetta'],
    'Multan':     ['Lahore', 'Karachi', 'Quetta'],
    'Quetta':     ['Rawalpindi', 'Peshawar', 'Multan', 'Karachi'],
    'Karachi':    ['Multan', 'Quetta']
}

# -----------------------------------------------
# BFS - Shortest Path
# -----------------------------------------------

def bfs_shortest_path(graph, start, goal):
    # Queue stores the path so far
    queue = deque()
    queue.append([start])

    visited = set()
    visited.add(start)

    while queue:
        path = queue.popleft()
        current = path[-1]

        # Goal found
        if current == goal:
            return path

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = path + [neighbor]
                queue.append(new_path)

    return None  # No path found

# -----------------------------------------------
# Run BFS
# -----------------------------------------------

start_city = 'Islamabad'
goal_city  = 'Karachi'

print("-" * 50)
print("  Finding Shortest Path using BFS")
print("-" * 50)
print(f"  Start : {start_city}")
print(f"  Goal  : {goal_city}")
print("-" * 50)

path = bfs_shortest_path(graph, start_city, goal_city)

if path:
    print(f"\n  Shortest Path Found!")
    print(f"\n  Route: {' -> '.join(path)}")
    print(f"\n  Total Cities Travelled: {len(path)}")
    print(f"  Total Stops in Between: {len(path) - 2}")
else:
    print("  No path found!")

print("\n" + "-" * 50)