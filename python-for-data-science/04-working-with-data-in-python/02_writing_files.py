
# ============================================================
# Module 4: Working with Data in Python
# File: 02_writing_files.py
# Topic: Writing Files with open()
# ============================================================

from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

# This is the output file that our program will create.
output_path = DATA_DIR / "output_notes.txt"


# ------------------------------------------------------------
# 1. WRITING TO A FILE
# ------------------------------------------------------------

# "w" means write mode.
# It creates a new file if it does not exist.
# If the file already exists, its previous content is replaced.

with open(output_path, "w") as file:
    file.write("Python for Data Science\n")
    file.write("Learning file handling in Python.\n")
    file.write("Practising the write() method.\n")

print("File written successfully.")


# ------------------------------------------------------------
# 2. READING THE WRITTEN CONTENT
# ------------------------------------------------------------

print("\nWritten File Content:")

with open(output_path, "r") as file:
    print(file.read())


# ------------------------------------------------------------
# 3. APPENDING CONTENT TO A FILE
# ------------------------------------------------------------

# "a" means append mode.
# It adds new content without deleting existing content.

with open(output_path, "a") as file:
    file.write("Pandas is useful for data analysis.\n")

print("\nNew content appended successfully.")


# ------------------------------------------------------------
# 4. READING THE UPDATED FILE
# ------------------------------------------------------------

print("\nUpdated File Content:")

with open(output_path, "r") as file:
    print(file.read())


# ------------------------------------------------------------
# 5. WRITING MULTIPLE LINES
# ------------------------------------------------------------

# writelines() writes a sequence of strings to a file.
# Newline characters must be included when needed.

lines = [
    "First line of the file.\n",
    "Second line of the file.\n",
    "Third line of the file.\n"
]

multiple_lines_path = DATA_DIR / "multiple_lines.txt"

with open(multiple_lines_path, "w") as file:
    file.writelines(lines)

print("Multiple lines written successfully.")


# ------------------------------------------------------------
# 6. FILE OPENING MODES
# ------------------------------------------------------------

# Common file modes:
#
# "r"  - Read
# "w"  - Write (overwrites existing content)
# "a"  - Append
# "x"  - Create a new file; raises an error if it exists
# "r+" - Read and write
#
# Always use with open() when possible so that
# Python automatically closes the file.
