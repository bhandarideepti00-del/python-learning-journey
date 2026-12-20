
# ============================================================
# Module 3: Python Programming Fundamentals
# File: 04_objects_and_classes.py
# Topic: Objects and Classes
# ============================================================


# ------------------------------------------------------------
# 1. CREATING A CLASS
# ------------------------------------------------------------

# A class is a blueprint for creating objects.
# The class defines the attributes and methods
# that its objects can have.

class Student:
    pass


# Creating an object from the Student class.
student1 = Student()

print("Student Object:", student1)


# ------------------------------------------------------------
# 2. CONSTRUCTOR AND INSTANCE ATTRIBUTES
# ------------------------------------------------------------

# __init__() is a special method that initializes
# an object's attributes when the object is created.

class Student:

    def __init__(self, name, age, semester):
        self.name = name
        self.age = age
        self.semester = semester


# Creating objects with different attribute values.
student1 = Student("Deepti", 20, 5)
student2 = Student("Praditi", 13, 0)

print("\nStudent 1:")
print("Name:", student1.name)
print("Age:", student1.age)
print("Semester:", student1.semester)

print("\nStudent 2:")
print("Name:", student2.name)
print("Age:", student2.age)
print("Semester:", student2.semester)


# ------------------------------------------------------------
# 3. INSTANCE METHODS
# ------------------------------------------------------------

# Methods are functions defined inside a class.
# self refers to the current object.

class Student:

    def __init__(self, name, program):
        self.name = name
        self.program = program

    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"I study {self.program}.")


student = Student("Deepti", "Computer Engineering")

print("\nStudent Introduction:")
student.introduce()


# ------------------------------------------------------------
# 4. MODIFYING OBJECT ATTRIBUTES
# ------------------------------------------------------------

class Course:

    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

    def display_course(self):
        print("Course:", self.course_name)
        print("Duration:", self.duration)


course1 = Course("Python for Data Science", "18 hours")

print("\nOriginal Course Details:")
course1.display_course()

# Updating an object's attribute.
course1.duration = "20 hours"

print("\nUpdated Course Details:")
course1.display_course()


# ------------------------------------------------------------
# 5. CLASS ATTRIBUTES
# ------------------------------------------------------------

# Class attributes are shared by all objects of a class,
# unless an object overrides the attribute.

class UniversityStudent:

    university = "Pokhara University"

    def __init__(self, name):
        self.name = name


student1 = UniversityStudent("Deepti")
student2 = UniversityStudent("Alex")

print("\nUniversity Details:")
print(student1.name, "-", student1.university)
print(student2.name, "-", student2.university)


# ------------------------------------------------------------
# 6. PRACTICAL EXAMPLE: BANK ACCOUNT
# ------------------------------------------------------------

class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance.")

    def display_balance(self):
        print("Account Holder:", self.account_holder)
        print("Current Balance:", self.balance)


account1 = BankAccount("Deepti", 5000)

print("\nBank Account Details:")
account1.display_balance()

account1.deposit(2000)
account1.withdraw(1500)

print("\nFinal Account Details:")
account1.display_balance()
