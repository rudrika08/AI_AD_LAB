from collections import deque
import time

try:
    import matplotlib.pyplot as plt
except Exception: 
    plt = None
city_graph = {
    "KIIT_Square": ["C6"],
    "C6": ["KIIT_Square", "C3", "C12"],
    "C3": ["C6", "KIMS"],
    "KIMS": ["C3", "C25"],
    "C12": ["C6", "C14"],
    "C14": ["C12", "C25"],
    "C25": ["C14", "KIMS"]
}
# -------------------------------------------------
# Simple Map Picture (Graph Visualization)
# -------------------------------------------------
def draw_city_map(graph):
    if plt is None:
        print("\n[Map not shown] matplotlib is not available in this environment.")
        return
    # Manual positions for a clear, readable layout
    pos = {
        "KIIT_Square": (0, 0),
        "C6": (1, 0),
        "C3": (2, 1),
        "KIMS": (3, 1),
        "C12": (2, -1),
        "C14": (3, -1),
        "C25": (4, 0),
    }
    plt.figure(figsize=(7, 4.5))
    # Draw edges
    for node, neighbors in graph.items():
        x1, y1 = pos[node]
        for nb in neighbors:
            x2, y2 = pos[nb]
            plt.plot([x1, x2], [y1, y2], color="#9aa0a6", linewidth=2, zorder=1)
    # Draw nodes
    for node, (x, y) in pos.items():
        plt.scatter(x, y, s=600, color="#1a73e8", zorder=2)
        plt.text(x, y, node, color="white", ha="center", va="center", fontsize=9, zorder=3)
    plt.title("City Map (Graph View)")
    plt.axis("off")
    plt.tight_layout()
    plt.show()
def bfs(graph, start, goal):
    visited = set()
    queue = deque([(start, [start])])
    nodes = 0
    while queue:
        node, path = queue.popleft()
        nodes += 1
        if node == goal:
            return path, nodes
        if node not in visited:
            visited.add(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor]))
    return None, nodes
# -------------------------------------------------
# DFS (May Not Give Shortest Path)
# -------------------------------------------------
def dfs(graph, start, goal):
    visited = set()
    stack = [(start, [start])]
    nodes = 0
    while stack:
        node, path = stack.pop()
        nodes += 1
        if node == goal:
            return path, nodes
        if node not in visited:
            visited.add(node)
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    return None, nodes
# -------------------------------------------------
# Bi-Directional BFS (Fastest)
# -------------------------------------------------
def bidirectional_bfs(graph, start, goal):
    if start == goal:
        return [start], 1
    q_start = deque([[start]])
    q_goal = deque([[goal]])
    v_start = {start: [start]}
    v_goal = {goal: [goal]}
    nodes = 0
    while q_start and q_goal:
        # From Start Side
        p1 = q_start.popleft()
        n1 = p1[-1]
        nodes += 1
        for nb in graph[n1]:
            if nb not in v_start:
                new_p = p1 + [nb]
                v_start[nb] = new_p
                if nb in v_goal:
                    return new_p + v_goal[nb][::-1][1:], nodes
                q_start.append(new_p)
        # From Goal Side
        p2 = q_goal.popleft()
        n2 = p2[-1]
        nodes += 1
        for nb in graph[n2]:
            if nb not in v_goal:
                new_p = p2 + [nb]
                v_goal[nb] = new_p
                if nb in v_start:
                    return v_start[nb] + new_p[::-1][1:], nodes
                q_goal.append(new_p)
    return None, nodes
# -------------------------------------------------
# Compare All Algorithms
# -------------------------------------------------
def compare_algorithms(graph, start, goal):
    print("\n----- ROUTE SEARCH COMPARISON -----\n")
    # BFS
    t1 = time.time()
    p1, n1 = bfs(graph, start, goal)
    t2 = time.time()
    # DFS
    t3 = time.time()
    p2, n2 = dfs(graph, start, goal)
    t4 = time.time()
    # Bi-BFS
    t5 = time.time()
    p3, n3 = bidirectional_bfs(graph, start, goal)
    t6 = time.time()
    print("BFS Result")
    print("Path:", " → ".join(p1))
    print("Nodes Explored:", n1)
    print("Time:", round(t2 - t1, 6), "sec\n")
    print("DFS Result")
    print("Path:", " → ".join(p2))
    print("Nodes Explored:", n2)
    print("Time:", round(t4 - t3, 6), "sec\n")
    print("Bi-Directional BFS Result")
    print("Path:", " → ".join(p3))
    print("Nodes Explored:", n3)
    print("Time:", round(t6 - t5, 6), "sec\n")
# -------------------------------------------------
# Main Program
# -------------------------------------------------
start = "KIIT_Square"
destination = "C25"
compare_algorithms(city_graph, start, destination)
draw_city_map(city_graph)
