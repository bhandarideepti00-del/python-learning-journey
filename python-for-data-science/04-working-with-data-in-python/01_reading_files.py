
# ============================================================
# Module 4: Working with Data in Python
# File: 01_reading_files.py
# Topic: Reading Files with open()
# ============================================================

from pathlib import Path

# Get the directory containing this Python script.
# This makes the file path independent of the terminal location.

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

file_path = DATA_DIR / "course_notes.txt"


# ------------------------------------------------------------
# 1. OPENING AND READING A FILE
# ------------------------------------------------------------

# open() opens a file.
# "r" means read mode.

file = open(file_path, "r")

content = file.read()

print("Complete File Content:")
print(content)

# Close the file after reading.
file.close()


# ------------------------------------------------------------
# 2. READING A FILE USING WITH OPEN()
# ------------------------------------------------------------

# The with statement automatically closes the file
# after the indented block finishes.

print("\nReading Using with open():")

with open(file_path, "r") as file:
    content = file.read()
    print(content)


# ------------------------------------------------------------
# 3. READING INDIVIDUAL LINES
# ------------------------------------------------------------

# readline() reads one line at a time.

print("\nReading One Line:")

with open(file_path, "r") as file:
    first_line = file.readline()
    print(first_line)


# ------------------------------------------------------------
# 4. READING ALL LINES INTO A LIST
# ------------------------------------------------------------

# readlines() returns a list containing each line.

print("\nReading All Lines:")

with open(file_path, "r") as file:
    lines = file.readlines()

    for line in lines:
        print(line.strip())


# ------------------------------------------------------------
# 5. ITERATING DIRECTLY THROUGH A FILE
# ------------------------------------------------------------

# A file object can be iterated over line by line.

print("\nIterating Through File:")

with open(file_path, "r") as file:
    for line_number, line in enumerate(file, start=1):
        print(f"Line {line_number}: {line.strip()}")


# ------------------------------------------------------------
# 6. CHECKING FILE INFORMATION
# ------------------------------------------------------------

print("\nFile Information:")
print("File Name:", file_path.name)
print("File Exists:", file_path.exists())

if file_path.exists():
    print("File Size:", file_path.stat().st_size, "bytes")
