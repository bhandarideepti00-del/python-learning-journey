
# ============================================================
# Module 1: Python Basics
# File: 04_string_operations.py
# Topic: String Operations
# ============================================================

# A string is a sequence of characters enclosed in quotes.

first_name = "Deepti"
last_name = "Bhandari"

# ------------------------------------------------------------
# String Concatenation
# ------------------------------------------------------------

# The + operator joins two strings.

full_name = first_name + " " + last_name

print("Full Name:", full_name)


# ------------------------------------------------------------
# String Length
# ------------------------------------------------------------

# len() returns the number of characters in a string.

print("Length:", len(full_name))


# ------------------------------------------------------------
# String Indexing
# ------------------------------------------------------------

# Indexing accesses an individual character.
# Python uses zero-based indexing.

print("First Character:", full_name[0])
print("Second Character:", full_name[1])

# Negative indexing starts from the end.
print("Last Character:", full_name[-1])


# ------------------------------------------------------------
# String Slicing
# ------------------------------------------------------------

# Slicing extracts a portion of a string.
# Syntax: string[start:end]

print("First Name:", full_name[0:6])
print("Last Name:", full_name[7:])

# Extract every second character
print("Every Second Character:", full_name[::2])


# ------------------------------------------------------------
# Built-in String Methods
# ------------------------------------------------------------

message = "  python for data science  "

print("Uppercase:", message.upper())
print("Lowercase:", message.lower())
print("Title Case:", message.title())
print("Without Extra Spaces:", message.strip())

# Replace part of a string
print("Replace:", message.replace("python", "Python"))

# Find the position of a substring
print("Find:", message.find("data"))


# ------------------------------------------------------------
# Formatted Strings (f-strings)
# ------------------------------------------------------------

course = "Python for Data Science"
module_number = 1

# f-strings allow variables to be inserted into strings.

print(f"I am studying {course}.")
print(f"Currently working on Module {module_number}.")
