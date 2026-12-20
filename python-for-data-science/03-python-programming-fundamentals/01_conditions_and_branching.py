
# ============================================================
# Module 3: Python Programming Fundamentals
# File: 01_conditions_and_branching.py
# Topic: Conditions and Branching
# ============================================================


# ------------------------------------------------------------
# 1. IF STATEMENT
# ------------------------------------------------------------

# An if statement executes a block of code only when
# its condition evaluates to True.

age = 20

if age >= 18:
    print("You are eligible to vote.")


# ------------------------------------------------------------
# 2. IF-ELSE STATEMENT
# ------------------------------------------------------------

# The else block executes when the if condition is False.

temperature = 15

if temperature > 25:
    print("\nThe weather is hot.")
else:
    print("\nThe weather is not hot.")


# ------------------------------------------------------------
# 3. IF-ELIF-ELSE STATEMENT
# ------------------------------------------------------------

# elif allows us to check multiple conditions.

marks = 82

if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D"
else:
    grade = "F"

print("\nMarks:", marks)
print("Grade:", grade)


# ------------------------------------------------------------
# 4. COMPARISON OPERATORS IN CONDITIONS
# ------------------------------------------------------------

first_number = 20
second_number = 10

if first_number > second_number:
    print("\nFirst number is greater.")
elif first_number < second_number:
    print("\nSecond number is greater.")
else:
    print("\nBoth numbers are equal.")


# ------------------------------------------------------------
# 5. LOGICAL OPERATORS IN CONDITIONS
# ------------------------------------------------------------

# and: Both conditions must be True.
# or: At least one condition must be True.
# not: Reverses the Boolean result.

age = 22
has_id = True

if age >= 18 and has_id:
    print("\nEntry permitted.")
else:
    print("\nEntry denied.")


# ------------------------------------------------------------
# 6. NESTED IF STATEMENTS
# ------------------------------------------------------------

# An if statement can be placed inside another if statement.

number = 12

if number > 0:
    if number % 2 == 0:
        print("\nThe number is positive and even.")
    else:
        print("\nThe number is positive and odd.")
else:
    print("\nThe number is zero or negative.")


# ------------------------------------------------------------
# 7. PRACTICAL EXAMPLE: SIMPLE LOGIN CHECK
# ------------------------------------------------------------

correct_username = "student"
correct_password = "python123"

entered_username = "student"
entered_password = "python123"

if entered_username == correct_username:
    if entered_password == correct_password:
        print("\nLogin successful.")
    else:
        print("\nIncorrect password.")
else:
    print("\nUsername not found.")
