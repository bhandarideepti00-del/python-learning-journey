
# ============================================================
# Module 5: Working with NumPy Arrays and Simple APIs
# File: 01_numpy_1d_arrays.py
# Topic: NumPy 1D Arrays
# ============================================================

import numpy as np


# ------------------------------------------------------------
# 1. INTRODUCTION TO NUMPY
# ------------------------------------------------------------

# NumPy is a Python library used for numerical computing.
# It provides an efficient array structure for storing
# and performing operations on numerical data.

# Create a one-dimensional NumPy array.
numbers = np.array([10, 20, 30, 40, 50])

print("NumPy Array:")
print(numbers)

# Check the type of the object.
print("\nObject Type:", type(numbers))


# ------------------------------------------------------------
# 2. ARRAY DATA TYPES
# ------------------------------------------------------------

# NumPy arrays contain elements of a common data type.

integer_array = np.array([1, 2, 3, 4, 5])
float_array = np.array([1.5, 2.5, 3.5, 4.5])

print("\nInteger Array:", integer_array)
print("Integer Data Type:", integer_array.dtype)

print("\nFloat Array:", float_array)
print("Float Data Type:", float_array.dtype)


# ------------------------------------------------------------
# 3. ARRAY ATTRIBUTES
# ------------------------------------------------------------

# ndim returns the number of dimensions.
# shape returns the dimensions of the array.
# size returns the total number of elements.
# dtype returns the data type of the elements.

print("\nArray Attributes:")
print("Dimensions:", numbers.ndim)
print("Shape:", numbers.shape)
print("Size:", numbers.size)
print("Data Type:", numbers.dtype)


# ------------------------------------------------------------
# 4. ACCESSING ARRAY ELEMENTS
# ------------------------------------------------------------

# NumPy uses zero-based indexing.

print("\nArray Indexing:")
print("First Element:", numbers[0])
print("Third Element:", numbers[2])
print("Last Element:", numbers[-1])


# ------------------------------------------------------------
# 5. ARRAY SLICING
# ------------------------------------------------------------

# Slicing extracts a section of an array.
# Syntax: array[start:stop:step]

print("\nArray Slicing:")
print("First Three Elements:", numbers[0:3])
print("From Second Element:", numbers[1:])
print("Every Second Element:", numbers[::2])


# ------------------------------------------------------------
# 6. MODIFYING ARRAY ELEMENTS
# ------------------------------------------------------------

numbers[0] = 100

print("\nModified Array:")
print(numbers)


# ------------------------------------------------------------
# 7. MATHEMATICAL OPERATIONS
# ------------------------------------------------------------

array_a = np.array([1, 2, 3])
array_b = np.array([4, 5, 6])

# Operations are performed element by element.

print("\nArray Operations:")

print("Addition:", array_a + array_b)
print("Subtraction:", array_a - array_b)
print("Multiplication:", array_a * array_b)
print("Division:", array_b / array_a)

# Scalar operations apply to every element.
print("Add 10:", array_a + 10)
print("Multiply by 2:", array_a * 2)


# ------------------------------------------------------------
# 8. NUMPY UNIVERSAL FUNCTIONS
# ------------------------------------------------------------

# Universal functions perform operations on array elements.

values = np.array([1, 4, 9, 16, 25])

print("\nUniversal Functions:")
print("Square Root:", np.sqrt(values))
print("Square:", np.square(values))
print("Exponential:", np.exp(np.array([1, 2, 3])))
print("Sine:", np.sin(np.array([0, np.pi / 2, np.pi])))


# ------------------------------------------------------------
# 9. DOT PRODUCT
# ------------------------------------------------------------

# The dot product multiplies corresponding elements
# and adds their products.

vector_a = np.array([1, 2, 3])
vector_b = np.array([4, 5, 6])

dot_product = np.dot(vector_a, vector_b)

print("\nDot Product:")
print(dot_product)

# Expected calculation:
# (1 * 4) + (2 * 5) + (3 * 6) = 32


# ------------------------------------------------------------
# 10. PRACTICAL EXAMPLE: STUDENT MARKS
# ------------------------------------------------------------

marks = np.array([85, 90, 78, 92, 88])

print("\nStudent Marks:")
print(marks)

print("Total Marks:", np.sum(marks))
print("Average Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))
