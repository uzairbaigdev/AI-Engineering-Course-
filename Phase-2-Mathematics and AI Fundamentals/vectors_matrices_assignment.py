"""Practice NumPy vector and matrix operations with verification."""

import numpy as np

# Part A: vector operations
vector_a = np.array([2, 4, 6, 8])
vector_b = np.array([1, 3, 5, 7])
scalar = 2.5

vector_sum = vector_a + vector_b
vector_difference = vector_a - vector_b
scaled_vector = scalar * vector_a
dot_product = np.dot(vector_a, vector_b)

# Part B: compatible 3 x 3 matrix operations.
# This matrix is invertible (its determinant is nonzero).
matrix_a = np.array(
    [
        [1, 2, 0],
        [0, 1, 1],
        [1, 0, 1],
    ],
    dtype=float,
)
matrix_b = np.array(
    [
        [2, 0, 1],
        [1, 3, 0],
        [0, 1, 2],
    ],
    dtype=float,
)

matrix_sum = matrix_a + matrix_b
matrix_difference = matrix_a - matrix_b
matrix_product = matrix_a @ matrix_b
matrix_transpose = matrix_a.T
identity_matrix = np.eye(3)
inverse_matrix_a = np.linalg.inv(matrix_a)
determinant_matrix_a = np.linalg.det(matrix_a)

# Part C: verify the expected dimensions and inverse.
expected_product_shape = (matrix_a.shape[0], matrix_b.shape[1])
product_shape_is_correct = matrix_product.shape == expected_product_shape
inverse_check = matrix_a @ inverse_matrix_a
inverse_is_identity = np.allclose(inverse_check, identity_matrix)

print("Part A - Vector operations")
print("Vector A:", vector_a)
print("Vector B:", vector_b)
print("Addition:", vector_sum)
print("Subtraction (A - B):", vector_difference)
print(f"Scalar multiplication ({scalar} * A):", scaled_vector)
print("Dot product:", dot_product)

print("\nPart B - Matrix operations")
print("Matrix A:\n", matrix_a)
print("Matrix B:\n", matrix_b)
print("Addition:\n", matrix_sum)
print("Subtraction (A - B):\n", matrix_difference)
print("Multiplication (A @ B):\n", matrix_product)
print("Transpose of A:\n", matrix_transpose)
print("3 x 3 identity matrix:\n", identity_matrix)
print("Inverse of A:\n", inverse_matrix_a)
print(f"Determinant of A: {determinant_matrix_a:.2f}")

print("\nPart C - Verification")
print("Matrix A shape:", matrix_a.shape)
print("Matrix B shape:", matrix_b.shape)
print("Product shape:", matrix_product.shape)
print("Expected product shape:", expected_product_shape)
print("Matrix multiplication dimensions are correct:", product_shape_is_correct)
print("A @ inverse(A):\n", inverse_check)
print("Inverse check is approximately the identity:", inverse_is_identity)

