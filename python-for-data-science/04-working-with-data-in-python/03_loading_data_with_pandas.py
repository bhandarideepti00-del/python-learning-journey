
# ============================================================
# Module 4: Working with Data in Python
# File: 03_loading_data_with_pandas.py
# Topic: Loading Data with Pandas
# ============================================================

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

file_path = DATA_DIR / "student_performance.csv"


# ------------------------------------------------------------
# 1. IMPORTING PANDAS
# ------------------------------------------------------------

# Pandas is a Python library used for data manipulation
# and analysis.
#
# It is commonly imported using the alias pd.


# ------------------------------------------------------------
# 2. LOADING A CSV FILE
# ------------------------------------------------------------

# read_csv() loads CSV data into a DataFrame.

df = pd.read_csv(file_path)

print("Complete Dataset:")
print(df)


# ------------------------------------------------------------
# 3. DISPLAYING THE FIRST AND LAST ROWS
# ------------------------------------------------------------

# head() displays the first five rows by default.

print("\nFirst Five Rows:")
print(df.head())

# tail() displays the last five rows by default.

print("\nLast Five Rows:")
print(df.tail())


# ------------------------------------------------------------
# 4. DATAFRAME INFORMATION
# ------------------------------------------------------------

# shape returns the number of rows and columns.

print("\nDataset Shape:")
print(df.shape)

# columns returns the column names.

print("\nColumn Names:")
print(df.columns)

# dtypes displays the data type of each column.

print("\nColumn Data Types:")
print(df.dtypes)


# ------------------------------------------------------------
# 5. DATAFRAME INFORMATION USING INFO()
# ------------------------------------------------------------

# info() displays information about the DataFrame,
# including column names, non-null values, and data types.

print("\nDataset Information:")
df.info()


# ------------------------------------------------------------
# 6. STATISTICAL SUMMARY
# ------------------------------------------------------------

# describe() generates descriptive statistics
# for numerical columns.

print("\nStatistical Summary:")
print(df.describe())


# ------------------------------------------------------------
# 7. ACCESSING INDIVIDUAL COLUMNS
# ------------------------------------------------------------

print("\nStudent Names:")
print(df["name"])

print("\nStudent Marks:")
print(df["marks"])
