
# ============================================================
# Module 2: Python Data Structures
# File: 01_lists_and_tuples.py
# Topic: Lists and Tuples
# ============================================================


# ------------------------------------------------------------
# 1. LISTS
# ------------------------------------------------------------

# A list is an ordered and mutable collection.
# Mutable means that elements can be changed after creation.

# Creating a list
fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Original List:", fruits)


# Accessing elements using indexing
# Python uses zero-based indexing.

print("\nAccessing List Elements:")
print("First Fruit:", fruits[0])
print("Second Fruit:", fruits[1])
print("Last Fruit:", fruits[-1])


# Slicing a list
# Syntax: list[start:end]

print("\nList Slicing:")
print("First Two Fruits:", fruits[0:2])
print("From Second Fruit:", fruits[1:])


# Updating a list element
fruits[1] = "Grapes"

print("\nUpdated List:", fruits)


# ------------------------------------------------------------
# 2. LIST METHODS
# ------------------------------------------------------------

# append() adds an element at the end of the list.
fruits.append("Pineapple")
print("\nAfter Append:", fruits)

# insert() adds an element at a specified position.
fruits.insert(1, "Banana")
print("After Insert:", fruits)

# remove() removes the specified element.
fruits.remove("Orange")
print("After Remove:", fruits)

# pop() removes and returns an element.
removed_fruit = fruits.pop()
print("Removed Fruit:", removed_fruit)
print("After Pop:", fruits)

# sort() sorts the list in ascending order.
fruits.sort()
print("Sorted List:", fruits)

# reverse() reverses the order of the list.
fruits.reverse()
print("Reversed List:", fruits)

# len() returns the number of elements.
print("Number of Fruits:", len(fruits))


# ------------------------------------------------------------
# 3. LIST OPERATIONS
# ------------------------------------------------------------

numbers = [10, 20, 30]
more_numbers = [40, 50]

# Concatenation joins two lists.
combined_numbers = numbers + more_numbers

print("\nCombined List:", combined_numbers)

# Membership checks whether an element exists.
print("Is 20 present?", 20 in numbers)

# Iterating through a list
print("\nIterating Through a List:")

for number in combined_numbers:
    print(number)


# ------------------------------------------------------------
# 4. TUPLES
# ------------------------------------------------------------

# A tuple is an ordered and immutable collection.
# Immutable means that its elements cannot be changed
# after the tuple is created.

coordinates = (10, 20, 30)

print("\nOriginal Tuple:", coordinates)

# Accessing tuple elements
print("First Element:", coordinates[0])
print("Last Element:", coordinates[-1])

# Tuple slicing
print("Tuple Slice:", coordinates[0:2])

# Tuple methods
marks = (85, 90, 85, 75, 85)

print("\nTuple Methods:")
print("Count of 85:", marks.count(85))
print("Index of 90:", marks.index(90))


# ------------------------------------------------------------
# 5. TUPLE UNPACKING
# ------------------------------------------------------------

# Tuple unpacking assigns tuple elements to variables.

student = ("Deepti", 20, "Computer Engineering")

student_name, student_age, student_program = student

print("\nTuple Unpacking:")
print("Name:", student_name)
print("Age:", student_age)
print("Program:", student_program)


# ------------------------------------------------------------
# 6. LISTS VS TUPLES
# ------------------------------------------------------------

# Lists are mutable, whereas tuples are immutable.

example_list = [1, 2, 3]
example_tuple = (1, 2, 3)

# Modifying a list is allowed.
example_list[0] = 100

print("\nModified List:", example_list)

# The following operation would raise a TypeError:
# example_tuple[0] = 100

print("Original Tuple:", example_tuple)
