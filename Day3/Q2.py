import numpy as np

def generate_matrix(m):
    total_elements = m * m
    
    num_ones = int(total_elements * 0.8)
    num_zeros = total_elements - num_ones
    
    matrix_elements = np.array([1] * num_ones + [0] * num_zeros)
    
    np.random.shuffle(matrix_elements)
    
    matrix = matrix_elements.reshape(m, m)
    
    return matrix

# def generate_matrixseventy(m):
#     total_elements = m * m
    
#     num_ones = int(total_elements * 0.7)
#     num_zeros = total_elements - num_ones
    
#     matrix_elements = np.array([1] * num_ones + [0] * num_zeros)
    
#     np.random.shuffle(matrix_elements)
    
#     matrix = matrix_elements.reshape(m, m)
    
#     return matrix

def matrix_stats(matrix):
    num_ones = np.sum(matrix == 1)
    num_zeros = np.sum(matrix == 0)
    
    print(f"Number of ones: {num_ones}")
    print(f"Number of zeros: {num_zeros}")

    percentage_ones = (num_ones / (num_ones + num_zeros)) * 100
    print(f"Percentage of ones: {percentage_ones:.2f}%")
    print(f"Percentage of zeros: {100 - percentage_ones:.2f}%")
    return num_ones, num_zeros;

#count all possible paths from top left to bottom right of matrix through 1s
def possible_paths(matrix):
    m = len(matrix)
    n = len(matrix[0])
    dp = [[0 for _ in range(n)] for _ in range(m)]
    dp[0][0] = 1
    for i in range(m):
        for j in range(n):
            if matrix[i][j] == 1:
                if i > 0:
                    dp[i][j] += dp[i - 1][j]
                if j > 0:
                    dp[i][j] += dp[i][j - 1]
    return dp[m - 1][n - 1]

#print path index like (0,0)->(0,1)->(1,1)->(1,2)->(2,2)
def print_path(matrix, i, j, path):
    if matrix[i][j] == 0:
        return
    path = path + f"({i},{j})"
    
    if i == len(matrix) - 1 and j == len(matrix[0]) - 1:
        print(path)
        return
    
    # Try moving down (i, j) -> (i+1, j)
    if i < len(matrix) - 1 and matrix[i+1][j] == 1:
        print_path(matrix, i + 1, j, path + "->")
    
    # Try moving right (i, j) -> (i, j+1)
    if j < len(matrix[0]) - 1 and matrix[i][j+1] == 1:
        print_path(matrix, i, j + 1, path + "->")


if __name__ == "__main__":
    
    m = int(input("Enter the size of matrix (m): "))
    
    matrix = generate_matrix(m)
    # matrixtwo = generate_matrixseventy(m)
    print(f"\n{m}×{m} Matrix with 70% ones and 30% zeros:")
    # print(matrixtwo)
    # matrix_stats(matrixtwo)
    
    
    print(f"\n{m}×{m} Matrix with 80% ones and 20% zeros:")
    print(matrix)
    num_ones, num_zeros = matrix_stats(matrix)
    # num_ones2, num_zeros2 = matrix_stats(matrixtwo)

    print(f"\nNumber of paths from top left to bottom right: {possible_paths(matrix)}")
    # print(f"Number of paths from top left to bottom right: {possible_paths(matrixtwo)}")

    print(f"\nPaths from top left to bottom right:")
    print_path(matrix, 0, 0, "")
    # print_path(matrixtwo, 0, 0, "")