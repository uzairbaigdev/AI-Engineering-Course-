"""Practice vector and matrix operations with NumPy."""

import numpy as np

vector_a = np.array([2, 4, 6])
vector_b = np.array([1, 3, 5])
scalar = 3

vector_sum = vector_a + vector_b
vector_difference = vector_a - vector_b
scaled_vector = scalar * vector_a
dot_product = np.dot(vector_a, vector_b)

matrix = np.array(
    [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
)
matrix_dimensions = matrix.shape
matrix_element_sum = np.sum(matrix)

print("Vector A:", vector_a)
print("Vector B:", vector_b)
print("Vector addition:", vector_sum)
print("Vector subtraction (A - B):", vector_difference)
print(f"Scalar multiplication ({scalar} * A):", scaled_vector)
print("Dot product (A · B):", dot_product)
print("\nMatrix:")
print(matrix)
print("Matrix dimensions (rows, columns):", matrix_dimensions)
print("Sum of all matrix elements:", matrix_element_sum)
