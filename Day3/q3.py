# Student Details
name = "Rudrika Panigrahi"
roll = 23052347
print("Student Name:", name)
print("Roll Number:", roll)

import numpy as np

def generate_matrix(m, n):
    """Generate M x N matrix with exactly 70% 1s and 30% 0s"""
    total_elements = m * n
    num_ones = int(total_elements * 0.7)
    num_zeros = total_elements - num_ones
    
    matrix_elements = np.array([1] * num_ones + [0] * num_zeros)
    np.random.shuffle(matrix_elements)
    matrix = matrix_elements.reshape(m, n)
    
    return matrix

def matrix_stats(matrix):
    """Display matrix statistics"""
    num_ones = np.sum(matrix == 1)
    num_zeros = np.sum(matrix == 0)
    total = num_ones + num_zeros
    
    print(f"Number of 1s: {num_ones} ({(num_ones/total)*100:.2f}%)")
    print(f"Number of 0s: {num_zeros} ({(num_zeros/total)*100:.2f}%)")

def find_all_paths(matrix, start, end):
    """Find all paths from start to end using Backtracking/DFS"""
    m, n = matrix.shape
    all_paths = []
    
    def backtrack(row, col, path, visited):
        # Base case: reached destination
        if (row, col) == end:
            all_paths.append(path.copy())
            return
        
        # Possible moves: Down, Right, Up, Left
        moves = [(1, 0, 'D'), (0, 1, 'R'), (-1, 0, 'U'), (0, -1, 'L')]
        
        for dr, dc, direction in moves:
            new_row, new_col = row + dr, col + dc
            
            # Check if valid move
            if (0 <= new_row < m and 0 <= new_col < n and 
                matrix[new_row][new_col] == 1 and 
                (new_row, new_col) not in visited):
                
                visited.add((new_row, new_col))
                path.append((new_row, new_col, direction))
                
                backtrack(new_row, new_col, path, visited)
                
                # Backtrack
                path.pop()
                visited.remove((new_row, new_col))
    
    # Start the search
    start_row, start_col = start
    if matrix[start_row][start_col] == 0:
        print("Start point is blocked (0)!")
        return []
    
    end_row, end_col = end
    if matrix[end_row][end_col] == 0:
        print("End point is blocked (0)!")
        return []
    
    visited = {start}
    initial_path = [(start_row, start_col, 'S')]
    backtrack(start_row, start_col, initial_path, visited)
    
    return all_paths

def print_paths(all_paths):
    """Display all paths found"""
    if all_paths:
        print(f"\nTotal paths found: {len(all_paths)}\n")       
        for i, path in enumerate(all_paths, 1):
            coords = " -> ".join([f"({r},{c})" for r, c, d in path])
            directions = "".join([d for r, c, d in path])
            print(f"Path {i}:")
            print(f"  Coordinates: {coords}")
            print(f"  Directions: {directions}")
            print()
            if i >= 20 and len(all_paths) > 20:
                print(f"  ... and {len(all_paths) - 20} more paths")
                break
    else:
        print("\nNo path exists from start to end!")
if __name__ == "__main__":
    # Input matrix dimensions
    m = int(input("Enter number of rows (M): "))
    n = int(input("Enter number of columns (N): "))
    
    # Generate matrix
    matrix = generate_matrix(m, n)
    
    print(f"\nGenerated {m}×{n} Matrix:")
    for row in matrix:
        print(" ".join(map(str, row))) 
    matrix_stats(matrix)  
    # Input start and end points
    print("\nEnter Start Point:")
    start_row = int(input("  Row (0 to {}): ".format(m-1)))
    start_col = int(input("  Column (0 to {}): ".format(n-1)))
    start = (start_row, start_col)
    
    print("\nEnter End Point:")
    end_row = int(input("  Row (0 to {}): ".format(m-1)))
    end_col = int(input("  Column (0 to {}): ".format(n-1)))
    end = (end_row, end_col)
    
    # Validate inputs
    if not (0 <= start_row < m and 0 <= start_col < n):
        print("Error: Start point out of bounds!")
    elif not (0 <= end_row < m and 0 <= end_col < n):
        print("Error: End point out of bounds!")
    else:
        print(f"FINDING ALL PATHS FROM {start} TO {end}")
        all_paths = find_all_paths(matrix, start, end)
        print_paths(all_paths)
