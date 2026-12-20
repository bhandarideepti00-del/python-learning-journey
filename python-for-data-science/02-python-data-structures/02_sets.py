
# ============================================================
# Module 2: Python Data Structures
# File: 02_sets.py
# Topic: Sets
# ============================================================


# ------------------------------------------------------------
# 1. CREATING SETS
# ------------------------------------------------------------

# A set is an unordered collection of unique elements.
# Duplicate elements are automatically removed.

numbers = {1, 2, 3, 4, 4, 5, 5}

print("Set:", numbers)

# Creating a set using set()
another_set = set([1, 2, 2, 3, 4])

print("Set from List:", another_set)

# An empty set must be created using set().
# {} creates an empty dictionary, not an empty set.

empty_set = set()

print("Empty Set:", empty_set)


# ------------------------------------------------------------
# 2. ADDING AND REMOVING ELEMENTS
# ------------------------------------------------------------

fruits = {"Apple", "Banana", "Mango"}

# add() inserts one element.
fruits.add("Orange")

print("\nAfter Adding:", fruits)

# update() inserts multiple elements.
fruits.update(["Grapes", "Pineapple"])

print("After Update:", fruits)

# remove() removes an element.
# It raises KeyError if the element does not exist.
fruits.remove("Banana")

print("After Remove:", fruits)

# discard() removes an element if present.
# It does not raise an error if the element is absent.
fruits.discard("Watermelon")

print("After Discard:", fruits)


# ------------------------------------------------------------
# 3. SET OPERATIONS
# ------------------------------------------------------------

set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print("\nSet A:", set_a)
print("Set B:", set_b)

# Union: Elements present in either set.
print("\nUnion:", set_a.union(set_b))

# Intersection: Elements common to both sets.
print("Intersection:", set_a.intersection(set_b))

# Difference: Elements in A but not in B.
print("Difference A - B:", set_a.difference(set_b))

# Symmetric difference: Elements in either set,
# but not in both.
print("Symmetric Difference:",
      set_a.symmetric_difference(set_b))


# ------------------------------------------------------------
# 4. MEMBERSHIP AND SET RELATIONSHIPS
# ------------------------------------------------------------

print("\nMembership:")
print("Is 3 in Set A?", 3 in set_a)
print("Is 10 in Set A?", 10 in set_a)

small_set = {1, 2}

# issubset() checks whether one set is contained in another.
print("\nIs small_set a subset of set_a?",
      small_set.issubset(set_a))

# issuperset() checks whether a set contains another set.
print("Is set_a a superset of small_set?",
      set_a.issuperset(small_set))


# ------------------------------------------------------------
# 5. PRACTICAL EXAMPLE
# ------------------------------------------------------------

# Suppose two students attend different workshops.
python_workshop = {"Alice", "Bob", "Charlie", "Deepti"}
ai_workshop = {"Bob", "Deepti", "Eve", "Frank"}

# Students attending either workshop
print("\nStudents in Either Workshop:",
      python_workshop.union(ai_workshop))

# Students attending both workshops
print("Students in Both Workshops:",
      python_workshop.intersection(ai_workshop))

# Students attending only the Python workshop
print("Only Python Workshop:",
      python_workshop.difference(ai_workshop))
