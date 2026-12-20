
# ============================================================
# Module 2: Python Data Structures
# File: 03_dictionaries.py
# Topic: Dictionaries
# ============================================================


# ------------------------------------------------------------
# 1. CREATING A DICTIONARY
# ------------------------------------------------------------

# A dictionary stores data as key-value pairs.
# Each key must be unique.

student = {
    "name": "Deepti",
    "age": 20,
    "program": "Computer Engineering",
    "semester": 5
}

print("Student Dictionary:", student)


# ------------------------------------------------------------
# 2. ACCESSING DICTIONARY ELEMENTS
# ------------------------------------------------------------

# Values can be accessed using their keys.

print("\nAccessing Values:")
print("Name:", student["name"])
print("Age:", student["age"])

# get() accesses a value without raising KeyError
# when the key is missing.

print("Email:", student.get("email"))
print("Email with Default:",
      student.get("email", "Not Provided"))


# ------------------------------------------------------------
# 3. ADDING AND UPDATING ELEMENTS
# ------------------------------------------------------------

# Adding a new key-value pair
student["email"] = "deepti@example.com"

print("\nAfter Adding Email:", student)

# Updating an existing value
student["age"] = 21

print("After Updating Age:", student)

# update() adds or updates multiple key-value pairs.
student.update({
    "semester": 6,
    "city": "Pokhara"
})

print("After Update:", student)


# ------------------------------------------------------------
# 4. REMOVING ELEMENTS
# ------------------------------------------------------------

# pop() removes an element using its key
removed_email = student.pop("email")

print("\nRemoved Email:", removed_email)
print("After Pop:", student)

# del removes a specified key-value pair
del student["city"]

print("After Del:", student)


# ------------------------------------------------------------
# 5. DICTIONARY METHODS
# ------------------------------------------------------------

# keys() returns all dictionary keys.
print("\nDictionary Keys:")
print(student.keys())

# values() returns all dictionary values.
print("\nDictionary Values:")
print(student.values())

# items() returns key-value pairs.
print("\nDictionary Items:")
print(student.items())


# ------------------------------------------------------------
# 6. ITERATING THROUGH A DICTIONARY
# ------------------------------------------------------------

print("\nIterating Through Dictionary:")

# Accessing each key and its corresponding value
for key, value in student.items():
    print(key, ":", value)


# ------------------------------------------------------------
# 7. NESTED DICTIONARIES
# ------------------------------------------------------------

# A dictionary can contain another dictionary.

students = {
    "student_1": {
        "name": "Deepti",
        "age": 20,
        "semester": 5
    },
    "student_2": {
        "name": "Praditi",
        "age": 13,
        "semester": 7
    }
}

print("\nNested Dictionary:")
print(students)

# Accessing values inside a nested dictionary
print("Student 1 Name:",
      students["student_1"]["name"])

print("Student 2 Age:",
      students["student_2"]["age"])


# ------------------------------------------------------------
# 8. PRACTICAL EXAMPLE
# ------------------------------------------------------------

# Representing subject marks using a dictionary.

marks = {
    "Python": 90,
    "Mathematics": 85,
    "Database Systems": 88,
    "Computer Architecture": 92
}

print("\nSubject Marks:")

for subject, score in marks.items():
    print(f"{subject}: {score}")

# Calculate the average marks.
average = sum(marks.values()) / len(marks)

print("Average Marks:", average)
