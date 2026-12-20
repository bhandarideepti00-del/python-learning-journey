
# ============================================================
# Module 4: Working with Data in Python
# File: 04_working_and_saving_data_with_pandas.py
# Topic: Working with and Saving Data using Pandas
# ============================================================

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

input_path = DATA_DIR / "student_performance.csv"
output_path = DATA_DIR / "processed_student_performance.csv"

# Load the dataset into a DataFrame.
df = pd.read_csv(input_path)

print("Original Dataset:")
print(df)


# ------------------------------------------------------------
# 1. SELECTING COLUMNS
# ------------------------------------------------------------

# Select one column.
names = df["name"]

print("\nStudent Names:")
print(names)

# Select multiple columns.
student_details = df[["name", "subject", "marks"]]

print("\nSelected Columns:")
print(student_details)


# ------------------------------------------------------------
# 2. FILTERING ROWS
# ------------------------------------------------------------

# Select students who scored 80 or above.

high_performers = df[df["marks"] >= 80]

print("\nStudents Scoring 80 or Above:")
print(high_performers)


# Select students with attendance greater than 90%.

high_attendance = df[df["attendance"] > 90]

print("\nStudents with Attendance Above 90:")
print(high_attendance)


# ------------------------------------------------------------
# 3. FILTERING WITH MULTIPLE CONDITIONS
# ------------------------------------------------------------

# & represents AND.
# | represents OR.
# Each condition must be enclosed in parentheses.

python_students = df[
    (df["subject"] == "Python") &
    (df["marks"] >= 80)
]

print("\nPython Students Scoring 80 or Above:")
print(python_students)


# ------------------------------------------------------------
# 4. ADDING A NEW COLUMN
# ------------------------------------------------------------

# Create a new column based on existing marks.

df["performance"] = df["marks"].apply(
    lambda mark: "Excellent" if mark >= 90
    else "Good" if mark >= 80
    else "Needs Improvement"
)

print("\nDataset with Performance Column:")
print(df)


# ------------------------------------------------------------
# 5. MODIFYING COLUMN VALUES
# ------------------------------------------------------------

# Add five marks to every student's score.
# clip() ensures that marks do not exceed 100.

df["adjusted_marks"] = (df["marks"] + 5).clip(upper=100)

print("\nAdjusted Marks:")
print(df[["name", "marks", "adjusted_marks"]])


# ------------------------------------------------------------
# 6. SORTING DATA
# ------------------------------------------------------------

# Sort students by marks in descending order.

sorted_students = df.sort_values(
    by="marks",
    ascending=False
)

print("\nStudents Sorted by Marks:")
print(sorted_students[["name", "marks"]])


# ------------------------------------------------------------
# 7. GROUPING DATA
# ------------------------------------------------------------

# groupby() groups rows based on a column.
# We calculate the average marks for each subject.

average_marks = df.groupby("subject")["marks"].mean()

print("\nAverage Marks by Subject:")
print(average_marks)


# ------------------------------------------------------------
# 8. SAVING THE PROCESSED DATASET
# ------------------------------------------------------------

# to_csv() saves a DataFrame as a CSV file.
#
# index=False prevents Pandas from adding the DataFrame
# index as an extra column in the output file.

df.to_csv(output_path, index=False)

print("\nProcessed Dataset Saved Successfully.")
print("Output File:", output_path)


# ------------------------------------------------------------
# 9. READING THE SAVED DATASET
# ------------------------------------------------------------

# Load the saved CSV file again to verify the result.

saved_df = pd.read_csv(output_path)

print("\nVerified Saved Dataset:")
print(saved_df)
