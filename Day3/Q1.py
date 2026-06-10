# Student Details
name = "Rudrika Panigrahi"
roll = 23052347
print("Student Name:", name)
print("Roll Number:", roll)

import random
M = int(input("Enter the size of the matrix (M): "))
matrix = []
for i in range(M):
    row = []
    for j in range(M):
        if random.random() < 0.7:
            row.append(1)
        else:
            row.append(0)
    matrix.append(row)
print(f"\nGenerated {M}x{M} Matrix:")
for row in matrix:
    print(" ".join(map(str, row)))
total_elements = M * M
count_ones = sum(row.count(1) for row in matrix)
count_zeros = sum(row.count(0) for row in matrix)

print(f"\nMatrix Statistics:")
print(f"Total elements: {total_elements}")
print(f"Count of 1s: {count_ones} ({(count_ones/total_elements)*100:.2f}%)")
print(f"Count of 0s: {count_zeros} ({(count_zeros/total_elements)*100:.2f}%)")
