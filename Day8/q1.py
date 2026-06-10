from itertools import permutations
# Distance matrix
distances = {
    'A': {'A': 0, 'B': 3, 'C': 2},
    'B': {'A': 3, 'B': 0, 'C': 1},
    'C': {'A': 2, 'B': 1, 'C': 0}
}
cities = ['A', 'B', 'C']
# Calculate total distance of a tour
def total_distance(tour):
    distance = 0
    for i in range(len(tour) - 1):
        distance += distances[tour[i]][tour[i + 1]]
    return distance
# Hill Climbing Algorithm - Generate and evaluate all tours
def hill_climbing():
    print("Q) Use Hill climbing algorithm to search the most efficient tour to visit a number of cities.")
    print("Cities: A, B, C")
    print()
    print("Distances between Cities:")
    print()
    print("    A   B   C")
    print("A   0   3   2")
    print("B   3   0   1")
    print("C   2   1   0")
    print()
    print("Possible Tours:")
    print()  
    # Generate all possible tours starting from A
    all_tours = []  
    for tour in permutations(cities):
        if tour[0] == 'A':  # Start from A
            total = total_distance(tour)
            all_tours.append((tour, total))  
    # Sort tours by distance
    all_tours.sort(key=lambda x: x[1])  
    # Display all tours
    for i, (tour, total) in enumerate(all_tours):
        tour_str = ""
        for j in range(len(tour) - 1):
            dist = distances[tour[j]][tour[j + 1]]
            tour_str += f"{tour[j]} --[{dist} km]--> "
        tour_str += f"{tour[-1]} | [{total} km]"      
        # Mark the most efficient tour
        if i == 0:
            tour_str += " (most efficient)"      
        print(tour_str)  
    return all_tours[0][0], all_tours[0][1]
# Run algorithm
best_tour, best_cost = hill_climbing()