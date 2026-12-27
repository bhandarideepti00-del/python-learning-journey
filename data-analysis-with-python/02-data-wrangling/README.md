# Module 2 – Cleaning and Preparing the Data (Data Wrangling)

## Overview

Data preprocessing, also known as data cleaning or data wrangling, is the process of transforming raw data into a clean, consistent, and suitable format for analysis.

Real-world datasets often contain missing values, inconsistent data types, different measurement scales, and categorical variables. This module explores techniques for identifying and handling these issues using Python.

## Learning Objectives

- Understand the importance of data preprocessing.
- Identify and handle missing values.
- Correct inconsistent data formats and data types.
- Apply data normalization techniques.
- Convert continuous numerical data into categorical groups using binning.
- Convert categorical variables into quantitative variables.

## Topics Covered

### 1. Pre-processing Data in Python
- Introduction to data preprocessing.
- Data cleaning and data wrangling.
- Identifying inconsistencies in datasets.
- Preparing raw data for analysis.

### 2. Dealing with Missing Values in Python
- Identifying missing values using `isnull()`.
- Counting missing values using `isnull().sum()`.
- Removing missing observations using `dropna()`.
- Replacing missing values using `fillna()`.
- Mean, median, and mode imputation.

### 3. Data Formatting in Python
- Understanding data types.
- Converting data types using `astype()`.
- Converting values using `pd.to_numeric()`.
- Standardizing inconsistent categorical values.
- Ensuring consistent units and formats.

### 4. Data Normalization in Python
- Understanding data normalization.
- Min-Max normalization.
- Z-score standardization.
- Using `MinMaxScaler` and `StandardScaler`.
- Understanding why normalization is important.

### 5. Binning in Python
- Understanding binning.
- Converting continuous numerical variables into categories.
- Creating bins using `pd.cut()`.
- Assigning meaningful labels to numerical intervals.

### 6. Turning Categorical Variables into Quantitative Variables
- Understanding categorical variables.
- Converting categorical data into numerical representations.
- One-hot encoding.
- Creating indicator variables using `pd.get_dummies()`.

## Practical Implementation

A sample automobile dataset will be used to demonstrate data preprocessing techniques.

The practical exercise includes:

- Creating a dataset with missing and inconsistent values.
- Identifying and handling missing values.
- Correcting data types.
- Standardizing categorical values.
- Applying Min-Max normalization and Z-score standardization.
- Creating horsepower categories using binning.
- Converting fuel types into indicator variables.
- Exporting the cleaned dataset to CSV.

## Libraries Required

- NumPy
- Pandas
- Scikit-learn

## Installation

```bash
python -m pip install numpy pandas scikit-learn
```

## Output

The program generates:

- `cleaned_automobile_data.csv` – the cleaned and transformed dataset.

## Course Reference

Cognitive Class – Data Analysis with Python (DA0101EN).

https://cognitiveclass.ai/courses/data-analysis-python/