import heapq

def uniform_cost_search(graph, start, goal):
    """
    Uniform Cost Search Algorithm
    
    Args:
        graph: Dictionary where keys are nodes and values are lists of (neighbor, cost) tuples
        start: Starting node
        goal: Goal node
    
    Returns:
        Tuple of (path, total_cost) if path exists, else (None, infinity)
    """
    # Priority queue: (cost, node, path)
    priority_queue = [(0, start, [start])]
    
    # Track visited nodes
    visited = set()
    
    while priority_queue:
        # Pop node with lowest cost
        cost, current, path = heapq.heappop(priority_queue)
        
        # Skip if already visited
        if current in visited:
            continue
        
        # Mark as visited
        visited.add(current)
        
        # Check if goal reached
        if current == goal:
            return path, cost
        
        # Explore neighbors
        for neighbor, edge_cost in graph.get(current, []):
            if neighbor not in visited:
                new_cost = cost + edge_cost
                new_path = path + [neighbor]
                heapq.heappush(priority_queue, (new_cost, neighbor, new_path))
    
    return None, float('inf')


# Example usage
if __name__ == "__main__":
    # Define a weighted graph as adjacency list
    # Format: node -> [(neighbor, cost), ...]
    graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('A', 1), ('C', 2), ('D', 5)],
        'C': [('A', 4), ('B', 2), ('D', 1)],
        'D': [('B', 5), ('C', 1), ('E', 3)],
        'E': [('D', 3)]
    }
    
    start = 'A'
    goal = 'E'
    
    path, cost = uniform_cost_search(graph, start, goal)
    
    if path:
        print(f"Shortest path from {start} to {goal}: {' -> '.join(path)}")
        print(f"Total cost: {cost}")
    else:
        print(f"No path found from {start} to {goal}")
