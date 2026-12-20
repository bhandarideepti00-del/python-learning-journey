
# ============================================================
# Module 1: Python Basics
# File: 03_expressions_and_variables.py
# Topic: Expressions, Variables, and Operators
# ============================================================

# A variable stores a value that can be used later.

first_number = 20
second_number = 5

print("First number:", first_number)
print("Second number:", second_number)


# ------------------------------------------------------------
# Arithmetic Operators
# ------------------------------------------------------------

print("\nArithmetic Operations:")

print("Addition:", first_number + second_number)
print("Subtraction:", first_number - second_number)
print("Multiplication:", first_number * second_number)
print("Division:", first_number / second_number)

# Floor division returns the quotient without the decimal part
print("Floor Division:", first_number // second_number)

# Modulus returns the remainder
print("Modulus:", first_number % second_number)

# Exponentiation means raising a number to a power
print("Exponentiation:", first_number ** second_number)


# ------------------------------------------------------------
# Comparison Operators
# ------------------------------------------------------------

print("\nComparison Operations:")

print(first_number == second_number)  # Equal to
print(first_number != second_number)  # Not equal to
print(first_number > second_number)   # Greater than
print(first_number < second_number)   # Less than
print(first_number >= second_number)  # Greater than or equal to
print(first_number <= second_number)  # Less than or equal to


# ------------------------------------------------------------
# Logical Operators
# ------------------------------------------------------------

print("\nLogical Operations:")

print(first_number > 10 and second_number < 10)
print(first_number > 10 or second_number > 10)
print(not(first_number > 10))


# ------------------------------------------------------------
# Updating Variables
# ------------------------------------------------------------

score = 50

score += 10  # Equivalent to score = score + 10
print("\nUpdated Score:", score)


# ------------------------------------------------------------
# Practical Example: Rectangle Area
# ------------------------------------------------------------

length = 10
width = 5

area = length * width

print("\nRectangle Area:")
print("Length:", length)
print("Width:", width)
print("Area:", area)
