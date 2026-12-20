
# ============================================================
# Module 3: Python Programming Fundamentals
# File: 02_loops.py
# Topic: Loops
# ============================================================


# ------------------------------------------------------------
# 1. FOR LOOP
# ------------------------------------------------------------

# A for loop iterates over the elements of a sequence.

fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Fruits:")

for fruit in fruits:
    print(fruit)


# ------------------------------------------------------------
# 2. USING RANGE()
# ------------------------------------------------------------

# range() generates a sequence of numbers.
# The ending value is excluded.

print("\nNumbers from 0 to 4:")

for number in range(5):
    print(number)


# range(start, stop, step)

print("\nEven Numbers from 2 to 10:")

for number in range(2, 11, 2):
    print(number)


# ------------------------------------------------------------
# 3. WHILE LOOP
# ------------------------------------------------------------

# A while loop continues executing as long as
# its condition remains True.

count = 1

print("\nWhile Loop:")

while count <= 5:
    print(count)
    count += 1


# ------------------------------------------------------------
# 4. BREAK STATEMENT
# ------------------------------------------------------------

# break terminates the loop immediately.

print("\nBreak Example:")

for number in range(1, 10):
    if number == 5:
        break

    print(number)


# ------------------------------------------------------------
# 5. CONTINUE STATEMENT
# ------------------------------------------------------------

# continue skips the current iteration and moves
# to the next iteration.

print("\nContinue Example:")

for number in range(1, 6):
    if number == 3:
        continue

    print(number)


# ------------------------------------------------------------
# 6. PASS STATEMENT
# ------------------------------------------------------------

# pass does nothing. It acts as a placeholder
# when a statement is syntactically required.

for number in range(3):
    pass

print("\nPass statement executed without any action.")


# ------------------------------------------------------------
# 7. NESTED LOOPS
# ------------------------------------------------------------

# A nested loop is a loop inside another loop.

print("\nMultiplication Table:")

for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end=" ")

    print()


# ------------------------------------------------------------
# 8. PRACTICAL EXAMPLE: SUM OF NUMBERS
# ------------------------------------------------------------

numbers = [10, 20, 30, 40, 50]

total = 0

for number in numbers:
    total += number

print("\nNumbers:", numbers)
print("Total Sum:", total)


# ------------------------------------------------------------
# 9. PRACTICAL EXAMPLE: FACTORIAL
# ------------------------------------------------------------

number = 5
factorial = 1

for value in range(1, number + 1):
    factorial *= value

print("\nNumber:", number)
print("Factorial:", factorial)
