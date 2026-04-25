# Task 2 - BFS and DFS Performance Comparison
# BCS Assignment - Data Structures

import random
import time
import pandas as pd
import matplotlib.pyplot as plt
from collections import deque

# -----------------------------------------------
# Build a Binary Tree from a list of numbers
# -----------------------------------------------

class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def insert(root, val):
    if root is None:
        return Node(val)
    if val < root.val:
        root.left = insert(root.left, val)
    else:
        root.right = insert(root.right, val)
    return root

def build_tree(numbers):
    root = None
    for num in numbers:
        root = insert(root, num)
    return root

# -----------------------------------------------
# BFS on Tree
# -----------------------------------------------

def bfs_tree(root, goal):
    if root is None:
        return False
    queue = deque()
    queue.append(root)
    while queue:
        node = queue.popleft()
        if node.val == goal:
            return True
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return False

# -----------------------------------------------
# DFS on Tree
# -----------------------------------------------

def dfs_tree(root, goal):
    if root is None:
        return False
    if root.val == goal:
        return True
    return dfs_tree(root.left, goal) or dfs_tree(root.right, goal)

# -----------------------------------------------
# Tree sizes
# -----------------------------------------------

sizes = [1000, 40000, 80000, 200000, 1000000]

bfs_times = []
dfs_times = []

print("Generating trees and running BFS & DFS...\n")
print(f"{'Tree Size':<12} {'BFS Time (s)':<20} {'DFS Time (s)':<20}")
print("-" * 52)

for size in sizes:
    # Generate random unique numbers
    numbers = random.sample(range(1, size * 10), size)

    # Goal is the second to last element in list (total_len - 220)
    goal = numbers[len(numbers) - 220]

    # Build the tree
    root = build_tree(numbers)

    # BFS timing
    start = time.time()
    bfs_tree(root, goal)
    bfs_time = time.time() - start
    bfs_times.append(round(bfs_time, 6))

    # DFS timing
    import sys
    sys.setrecursionlimit(2000000)
    start = time.time()
    dfs_tree(root, goal)
    dfs_time = time.time() - start
    dfs_times.append(round(dfs_time, 6))

    print(f"{size:<12} {bfs_time:<20.6f} {dfs_time:<20.6f}")

# -----------------------------------------------
# DataFrame
# -----------------------------------------------

print("\n--- Results DataFrame ---\n")
df = pd.DataFrame({
    'Tree Size': sizes,
    'BFS Time (s)': bfs_times,
    'DFS Time (s)': dfs_times
})
print(df.to_string(index=False))

# -----------------------------------------------
# Bar Chart
# -----------------------------------------------

x = range(len(sizes))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))

bars1 = ax.bar([i - width/2 for i in x], bfs_times, width, label='BFS Time', color='steelblue')
bars2 = ax.bar([i + width/2 for i in x], dfs_times, width, label='DFS Time', color='tomato')

ax.set_xlabel('Tree Size')
ax.set_ylabel('Time (seconds)')
ax.set_title('BFS vs DFS Execution Time for Different Tree Sizes')
ax.set_xticks(list(x))
ax.set_xticklabels([str(s) for s in sizes], rotation=15)
ax.legend()

plt.tight_layout()
plt.savefig('task2_chart.png')
plt.show()

print("\nChart saved as task2_chart.png")