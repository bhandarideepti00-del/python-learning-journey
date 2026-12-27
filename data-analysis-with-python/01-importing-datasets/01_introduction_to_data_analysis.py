
# ============================================================
# MODULE 1: INTRODUCTION TO DATA ANALYSIS WITH PYTHON
# ============================================================

# 1. IMPORTING PYTHON PACKAGES
# ------------------------------------------------------------

import numpy as np
import pandas as pd

# NumPy: Numerical calculations and array operations.
# Pandas: Working with datasets using Series and DataFrames.
# Matplotlib: Data visualization.
# SciPy: Scientific and statistical computing.
# Scikit-learn: Machine learning.

print("=" * 60)
print("INTRODUCTION TO DATA ANALYSIS WITH PYTHON")
print("=" * 60)


# 2. UNDERSTANDING THE PROBLEM
# ------------------------------------------------------------

# Problem:
# A retail business wants to understand its sales performance.
#
# We want to investigate:
# - Total revenue
# - Best-performing products
# - Sales performance across cities
# - Average order value
# - Missing values in the dataset

print("\n1. UNDERSTANDING THE PROBLEM")

print("Objective: Analyze retail sales data to identify")
print("basic business insights.")


# 3. UNDERSTANDING THE DATA
# ------------------------------------------------------------

# Creating a sample retail sales dataset.
# Each row represents one sales transaction.

data = {
    "Order_ID": [101, 102, 103, 104, 105,
                 106, 107, 108, 109, 110],

    "Product": [
        "Laptop", "Phone", "Tablet", "Laptop", "Phone",
        "Tablet", "Laptop", "Phone", "Tablet", "Laptop"
    ],

    "Category": [
        "Electronics", "Electronics", "Electronics",
        "Electronics", "Electronics", "Electronics",
        "Electronics", "Electronics", "Electronics",
        "Electronics"
    ],

    "City": [
        "Kathmandu", "Pokhara", "Kathmandu", "Chitwan",
        "Pokhara", "Kathmandu", "Chitwan", "Kathmandu",
        "Pokhara", "Kathmandu"
    ],

    "Quantity": [2, 3, 1, 1, 2, 4, 1, 2, 3, 1],

    "Unit_Price": [
        90000, 30000, 45000, 90000, 30000,
        45000, 90000, 30000, 45000, 90000
    ]
}

# Convert the dictionary into a Pandas DataFrame.

df = pd.DataFrame(data)

# Calculate revenue for each transaction.

df["Revenue"] = df["Quantity"] * df["Unit_Price"]

print("\n2. ORIGINAL DATASET")

print(df)


# 4. UNDERSTANDING DATASET STRUCTURE
# ------------------------------------------------------------

print("\n3. FIRST FIVE ROWS")

print(df.head())

print("\nLAST FIVE ROWS")

print(df.tail())

print("\nDATASET INFORMATION")

df.info()

print("\nDATASET DIMENSIONS")

print("Rows and columns:", df.shape)

print("\nCOLUMN NAMES")

print(df.columns.tolist())

print("\nDATA TYPES")

print(df.dtypes)


# 5. IMPORTING AND EXPORTING DATA
# ------------------------------------------------------------

# Export the dataset to a CSV file.

df.to_csv("retail_sales.csv", index=False)

print("\n4. DATA EXPORTED SUCCESSFULLY")


# Import the CSV file back into Python.

sales_data = pd.read_csv("retail_sales.csv")

print("\nIMPORTED DATASET")

print(sales_data.head())


# 6. GETTING STARTED WITH DATA ANALYSIS
# ------------------------------------------------------------

print("\n5. BASIC STATISTICAL SUMMARY")

print(sales_data.describe())

# Calculate total revenue.

total_revenue = sales_data["Revenue"].sum()

print("\nTOTAL REVENUE:")

print(total_revenue)

# Calculate average order value.

average_order_value = sales_data["Revenue"].mean()

print("\nAVERAGE ORDER VALUE:")

print(average_order_value)

# Find total quantity sold.

total_quantity = sales_data["Quantity"].sum()

print("\nTOTAL QUANTITY SOLD:")

print(total_quantity)


# 7. ANALYZING PRODUCT PERFORMANCE
# ------------------------------------------------------------

print("\n6. REVENUE BY PRODUCT")

product_revenue = sales_data.groupby("Product")["Revenue"].sum()

print(product_revenue)

# Identify the product generating the highest revenue.

best_product = product_revenue.idxmax()

print("\nHIGHEST REVENUE PRODUCT:")

print(best_product)


# 8. ANALYZING CITY PERFORMANCE
# ------------------------------------------------------------

print("\n7. REVENUE BY CITY")

city_revenue = sales_data.groupby("City")["Revenue"].sum()

print(city_revenue)

# Identify the city generating the highest revenue.

best_city = city_revenue.idxmax()

print("\nHIGHEST REVENUE CITY:")

print(best_city)


# 9. CHECKING MISSING VALUES
# ------------------------------------------------------------

print("\n8. MISSING VALUES")

print(sales_data.isnull().sum())


# 10. CHECKING UNIQUE VALUES
# ------------------------------------------------------------

print("\n9. UNIQUE PRODUCTS")

print(sales_data["Product"].unique())

print("\nUNIQUE CITIES")

print(sales_data["City"].unique())


# 11. FINAL SUMMARY
# ------------------------------------------------------------

print("\n" + "=" * 60)

print("DATA ANALYSIS SUMMARY")

print("=" * 60)

print("Total Revenue:", total_revenue)

print("Average Order Value:", average_order_value)

print("Total Quantity Sold:", total_quantity)

print("Best Performing Product:", best_product)

print("Best Performing City:", best_city)

print("=" * 60)

print("\nINTRODUCTORY DATA ANALYSIS COMPLETED!")
