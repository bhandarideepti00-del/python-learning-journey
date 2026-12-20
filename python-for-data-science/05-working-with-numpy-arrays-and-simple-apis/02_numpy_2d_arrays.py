
# ============================================================
# Module 5: Working with NumPy Arrays and Simple APIs
# File: 02_numpy_2d_arrays.py
# Topic: NumPy 2D Arrays
# ============================================================

import numpy as np


# ------------------------------------------------------------
# 1. CREATING A 2D ARRAY
# ------------------------------------------------------------

# A two-dimensional array consists of rows and columns.

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Two-Dimensional Array:")
print(matrix)


# ------------------------------------------------------------
# 2. ARRAY ATTRIBUTES
# ------------------------------------------------------------

print("\nArray Attributes:")

print("Dimensions:", matrix.ndim)
print("Shape:", matrix.shape)
print("Total Elements:", matrix.size)
print("Data Type:", matrix.dtype)


# ------------------------------------------------------------
# 3. ACCESSING ELEMENTS
# ------------------------------------------------------------

# Syntax: array[row_index, column_index]

print("\nAccessing Elements:")
print("First Row, First Column:", matrix[0, 0])
print("Second Row, Third Column:", matrix[1, 2])
print("Third Row, Second Column:", matrix[2, 1])


# ------------------------------------------------------------
# 4. ACCESSING ROWS AND COLUMNS
# ------------------------------------------------------------

# Select an entire row.
print("\nFirst Row:")
print(matrix[0, :])

# Select an entire column.
print("\nSecond Column:")
print(matrix[:, 1])


# ------------------------------------------------------------
# 5. SLICING 2D ARRAYS
# ------------------------------------------------------------

# Select the first two rows and first two columns.

sub_matrix = matrix[0:2, 0:2]

print("\nSubmatrix:")
print(sub_matrix)


# ------------------------------------------------------------
# 6. MATRIX ADDITION AND SUBTRACTION
# ------------------------------------------------------------

matrix_a = np.array([
    [1, 2],
    [3, 4]
])

matrix_b = np.array([
    [5, 6],
    [7, 8]
])

print("\nMatrix A:")
print(matrix_a)

print("\nMatrix B:")
print(matrix_b)

print("\nMatrix Addition:")
print(matrix_a + matrix_b)

print("\nMatrix Subtraction:")
print(matrix_a - matrix_b)


# ------------------------------------------------------------
# 7. ELEMENT-WISE MULTIPLICATION
# ------------------------------------------------------------

# The * operator multiplies corresponding elements.

print("\nElement-wise Multiplication:")
print(matrix_a * matrix_b)


# ------------------------------------------------------------
# 8. MATRIX MULTIPLICATION
# ------------------------------------------------------------

# np.dot() performs matrix multiplication for 2D arrays.
# The number of columns in the first matrix must equal
# the number of rows in the second matrix.

print("\nMatrix Multiplication:")
print(np.dot(matrix_a, matrix_b))

# The @ operator also performs matrix multiplication.
print("\nMatrix Multiplication Using @:")
print(matrix_a @ matrix_b)


# ------------------------------------------------------------
# 9. TRANSPOSE OF A MATRIX
# ------------------------------------------------------------

# Transpose converts rows into columns and columns into rows.

print("\nOriginal Matrix:")
print(matrix_a)

print("\nTransposed Matrix:")
print(matrix_a.T)


# ------------------------------------------------------------
# 10. PRACTICAL EXAMPLE: SUBJECT MARKS
# ------------------------------------------------------------

# Each row represents a student.
# Each column represents a subject.

student_marks = np.array([
    [85, 90, 88],
    [78, 82, 80],
    [92, 95, 91]
])

print("\nStudent Marks:")
print(student_marks)

# Calculate total marks for each student.
print("\nTotal Marks Per Student:")
print(np.sum(student_marks, axis=1))

# Calculate average marks for each subject.
print("\nAverage Marks Per Subject:")
print(np.mean(student_marks, axis=0))
