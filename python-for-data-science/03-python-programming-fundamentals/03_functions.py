
# ============================================================
# Module 3: Python Programming Fundamentals
# File: 03_functions.py
# Topic: Functions
# ============================================================


# ------------------------------------------------------------
# 1. DEFINING AND CALLING A FUNCTION
# ------------------------------------------------------------

# A function is defined using the def keyword.

def greet():
    print("Hello! Welcome to Python Programming.")


# Calling the function executes its code.
greet()


# ------------------------------------------------------------
# 2. FUNCTIONS WITH PARAMETERS
# ------------------------------------------------------------

# Parameters allow us to pass information into functions.

def greet_student(name):
    print(f"Hello, {name}!")


greet_student("Deepti")
greet_student("Praditi")


# ------------------------------------------------------------
# 3. FUNCTIONS WITH MULTIPLE PARAMETERS
# ------------------------------------------------------------

def add_numbers(first_number, second_number):
    result = first_number + second_number
    print("Sum:", result)


add_numbers(10, 20)
add_numbers(50, 25)


# ------------------------------------------------------------
# 4. RETURN STATEMENT
# ------------------------------------------------------------

# return sends a result back to the place
# where the function was called.

def multiply_numbers(a, b):
    return a * b


product = multiply_numbers(5, 4)

print("\nProduct:", product)


# ------------------------------------------------------------
# 5. DEFAULT PARAMETERS
# ------------------------------------------------------------

# A default parameter value is used when an argument
# is not provided during the function call.

def introduce(name, course="Python for Data Science"):
    print(f"My name is {name}.")
    print(f"I am studying {course}.")


print("\nDefault Parameter:")
introduce("Deepti")

print("\nCustom Parameter:")
introduce("Deepti", "Computer Engineering")


# ------------------------------------------------------------
# 6. KEYWORD ARGUMENTS
# ------------------------------------------------------------

# Keyword arguments specify parameter names
# when calling a function.

def student_details(name, age, semester):
    print("Name:", name)
    print("Age:", age)
    print("Semester:", semester)


print("\nStudent Details:")
student_details(
    semester=5,
    name="Deepti",
    age=20
)


# ------------------------------------------------------------
# 7. LOCAL AND GLOBAL VARIABLES
# ------------------------------------------------------------

# A local variable is defined inside a function.
# It can normally be accessed only inside that function.

course_name = "Python for Data Science"  # Global variable


def display_course():
    student_name = "Deepti"  # Local variable

    print("\nStudent:", student_name)
    print("Course:", course_name)


display_course()


# ------------------------------------------------------------
# 8. PRACTICAL EXAMPLE: CALCULATING AVERAGE
# ------------------------------------------------------------

def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)

    return average


student_marks = [85, 90, 78, 92, 88]

average_marks = calculate_average(student_marks)

print("\nStudent Marks:", student_marks)
print("Average Marks:", average_marks)


# ------------------------------------------------------------
# 9. FUNCTION RETURNING MULTIPLE VALUES
# ------------------------------------------------------------

def calculate(a, b):
    addition = a + b
    subtraction = a - b

    return addition, subtraction


sum_result, difference_result = calculate(20, 10)

print("\nAddition:", sum_result)
print("Subtraction:", difference_result)
