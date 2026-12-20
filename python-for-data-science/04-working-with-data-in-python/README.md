# Working with Data in Python

## Course

**Python for Data Science – PY0101EN**

Reference: [Cognitive Class](https://apps.cognitiveclass.ai/learning/course/course-v1:CognitiveClass+PY0101EN+v3/home)

## Overview

This module introduces file handling and data manipulation using Python.

It begins with reading and writing files using Python's built-in `open()` function. It then introduces Pandas, a Python library used for loading, exploring, manipulating, and saving structured datasets.

## Learning Objectives

By completing this module, I aim to understand how to:

- Open and read text files using Python.
- Understand file opening modes.
- Use `with open()` for safe file handling.
- Write and append content to files.
- Import the Pandas library.
- Load CSV datasets into Pandas DataFrames.
- Inspect datasets using DataFrame attributes and methods.
- Select and filter rows and columns.
- Modify and create DataFrame columns.
- Sort and group data.
- Save processed datasets to CSV files.

## Topics Covered

### 1. Reading Files with open
- Opening files using `open()`
- Reading complete files using `read()`
- Reading lines using `readline()` and `readlines()`
- Using `with open()`
- Understanding file paths

### 2. Writing Files with open
- Writing files using `write()`
- Understanding write mode (`w`)
- Understanding append mode (`a`)
- Writing multiple lines
- Reading and writing text files safely

### 3. Loading Data with Pandas
- Importing Pandas
- Understanding DataFrames
- Loading CSV files using `read_csv()`
- Inspecting data using `head()`, `tail()`, and `info()`
- Understanding rows, columns, and data types
- Generating statistical summaries using `describe()`

### 4. Working with and Saving Data with Pandas
- Selecting rows and columns
- Filtering DataFrames
- Adding and modifying columns
- Sorting data
- Grouping data
- Saving processed datasets using `to_csv()`

## Files in This Module

| File | Topics |
|---|---|
| `01_reading_files.py` | Reading text files and file handling |
| `02_writing_files.py` | Writing, appending, and saving text |
| `03_loading_data_with_pandas.py` | Loading and inspecting CSV datasets |
| `04_working_and_saving_data_with_pandas.py` | Data selection, filtering, modification, grouping, and saving |

## Dataset

The `data/` directory contains:

- `course_notes.txt`: Sample text file for file handling.
- `student_performance.csv`: Sample student performance dataset for Pandas exercises.

## Installation

Pandas is an external Python library. Install it using:

```bash
python -m pip install pandas
```

## How to Run

Run the Python scripts from this module directory:

```bash
python 01_reading_files.py
python 02_writing_files.py
python 03_loading_data_with_pandas.py
python 04_working_and_saving_data_with_pandas.py
```

## Progress

- [ ] Reading files with open
- [ ] Writing files with open
- [ ] Loading data with Pandas
- [ ] Working with and Saving data with Pandas
- [ ] Run and understand all examples

## Learning Approach

This module uses sample text files and a student performance dataset to demonstrate file handling and data manipulation.

The objective is to understand how raw data can be loaded, explored, transformed, and saved using Python and Pandas.