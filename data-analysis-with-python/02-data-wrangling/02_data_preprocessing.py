
# ============================================================
# MODULE 2: CLEANING AND PREPARING THE DATA
# DATA WRANGLING USING PYTHON
# ============================================================

import numpy as np
import pandas as pd

from sklearn.preprocessing import MinMaxScaler, StandardScaler


print("=" * 65)
print("MODULE 2: DATA PREPROCESSING AND DATA WRANGLING")
print("=" * 65)


# ------------------------------------------------------------
# 1. PRE-PROCESSING DATA IN PYTHON
# ------------------------------------------------------------

# Data preprocessing is the process of transforming raw data
# into a clean and suitable format for analysis.
#
# Main preprocessing activities:
# 1. Handling missing values
# 2. Correcting data formats
# 3. Normalizing numerical variables
# 4. Binning numerical variables
# 5. Encoding categorical variables


# Creating a sample automobile dataset.
# Some values are intentionally missing or inconsistent.

data = {
    "car_name": [
        "Car A", "Car B", "Car C", "Car D",
        "Car E", "Car F", "Car G", "Car H",
        "Car I", "Car J", "Car K", "Car L"
    ],

    "fuel_type": [
        "Gas", "diesel", "GAS", "Diesel",
        "gas", "diesel", None, "Gas",
        "Diesel", "gas", "diesel", "Gas"
    ],

    "horsepower": [
        "130", "110", "?", "150",
        "95", "120", "140", None,
        "105", "180", "115", "200"
    ],

    "engine_size": [
        2.0, 2.2, 1.6, 2.5,
        1.4, 2.0, 2.4, 1.8,
        1.5, 3.0, 2.0, 3.2
    ],

    "city_mpg": [
        25, 30, 35, 20, 32, 28,
        22, 33, 31, 18, 29, 15
    ],

    "price": [
        "20000", "25000", "18000", "35000",
        "15000", "22000", "30000", "21000",
        "16000", "45000", None, "55000"
    ]
}

df = pd.DataFrame(data)

print("\n1. ORIGINAL DATASET")

print(df)


# ------------------------------------------------------------
# 2. DEALING WITH MISSING VALUES IN PYTHON
# ------------------------------------------------------------

print("\n2. IDENTIFYING MISSING VALUES")

# Identify missing values in each column.

print(df.isnull())

# Count missing values in each column.

print("\nMISSING VALUES COUNT:")

print(df.isnull().sum())

# Replace question marks with NaN.
# This allows Pandas to recognize them as missing values.

df["horsepower"] = df["horsepower"].replace("?", np.nan)

# Convert horsepower and price into numeric data.
# Invalid values are converted to NaN.

df["horsepower"] = pd.to_numeric(
    df["horsepower"],
    errors="coerce"
)

df["price"] = pd.to_numeric(
    df["price"],
    errors="coerce"
)

print("\nMISSING VALUES AFTER CONVERSION:")

print(df.isnull().sum())


# Handling missing numerical values using the median.

# Median is useful when numerical data contains extreme values.

horsepower_median = df["horsepower"].median()

df["horsepower"] = df["horsepower"].fillna(
    horsepower_median
)

price_median = df["price"].median()

df["price"] = df["price"].fillna(price_median)


# Handling missing categorical values using the mode.

fuel_mode = df["fuel_type"].mode()[0]

df["fuel_type"] = df["fuel_type"].fillna(fuel_mode)

print("\nDATASET AFTER HANDLING MISSING VALUES")

print(df)

print("\nMISSING VALUES AFTER CLEANING:")

print(df.isnull().sum())


# ------------------------------------------------------------
# 3. DATA FORMATTING IN PYTHON
# ------------------------------------------------------------

print("\n3. DATA FORMATTING")

# Convert columns into appropriate data types.

df["horsepower"] = df["horsepower"].astype(int)

df["price"] = df["price"].astype(float)

df["engine_size"] = df["engine_size"].astype(float)

df["city_mpg"] = df["city_mpg"].astype(int)

# Standardize categorical values.
# Convert all fuel types into lowercase and remove extra spaces.

df["fuel_type"] = (
    df["fuel_type"]
    .str.strip()
    .str.lower()
)

# Standardize different representations of gasoline.

df["fuel_type"] = df["fuel_type"].replace({
    "gas": "gasoline",
    "diesel": "diesel"
})

print("\nFORMATTED DATA TYPES:")

print(df.dtypes)

print("\nSTANDARDIZED FUEL TYPES:")

print(df["fuel_type"].unique())


# ------------------------------------------------------------
# 4. DATA NORMALIZATION IN PYTHON
# ------------------------------------------------------------

print("\n4. DATA NORMALIZATION")

# Normalization brings numerical variables into comparable scales.
#
# Min-Max Normalization:
# X_normalized = (X - X_min) / (X_max - X_min)
#
# Z-score Standardization:
# Z = (X - Mean) / Standard Deviation

# Select numerical columns for normalization.

numerical_columns = [
    "horsepower",
    "engine_size",
    "city_mpg",
    "price"
]

# Min-Max Normalization

minmax_scaler = MinMaxScaler()

df_minmax = df.copy()

df_minmax[
    [column + "_minmax" for column in numerical_columns]
] = minmax_scaler.fit_transform(
    df[numerical_columns]
)

print("\nMIN-MAX NORMALIZATION:")

print(
    df_minmax[
        [column + "_minmax" for column in numerical_columns]
    ].head()
)

# Z-score Standardization

standard_scaler = StandardScaler()

df_standard = df.copy()

df_standard[
    [column + "_standardized" for column in numerical_columns]
] = standard_scaler.fit_transform(
    df[numerical_columns]
)

print("\nZ-SCORE STANDARDIZATION:")

print(
    df_standard[
        [
            column + "_standardized"
            for column in numerical_columns
        ]
    ].head()
)


# ------------------------------------------------------------
# 5. BINNING IN PYTHON
# ------------------------------------------------------------

print("\n5. BINNING")

# Binning converts continuous numerical values into categories.
#
# We will categorize cars according to their horsepower.

bins = [0, 100, 150, 300]

labels = ["Low", "Medium", "High"]

df["horsepower_category"] = pd.cut(
    df["horsepower"],
    bins=bins,
    labels=labels,
    include_lowest=True
)

print("\nHORSEPOWER BINNING:")

print(
    df[
        ["car_name", "horsepower", "horsepower_category"]
    ]
)

# Count the number of cars in each category.

print("\nCARS IN EACH HORSEPOWER CATEGORY:")

print(df["horsepower_category"].value_counts())


# ------------------------------------------------------------
# 6. TURNING CATEGORICAL VARIABLES INTO QUANTITATIVE VARIABLES
# ------------------------------------------------------------

print("\n6. CATEGORICAL VARIABLE ENCODING")

# Machine learning algorithms often require numerical inputs.
#
# One-hot encoding creates separate indicator columns
# for each category.

fuel_encoding = pd.get_dummies(
    df["fuel_type"],
    prefix="fuel",
    dtype=int
)

print("\nONE-HOT ENCODED FUEL TYPES:")

print(fuel_encoding)

# Combine the encoded columns with the original DataFrame.

df_encoded = pd.concat(
    [df, fuel_encoding],
    axis=1
)

print("\nDATASET AFTER ONE-HOT ENCODING:")

print(df_encoded)


# ------------------------------------------------------------
# 7. EXPORTING THE CLEANED DATASET
# ------------------------------------------------------------

# Export the final processed dataset to a CSV file.

df_encoded.to_csv(
    "cleaned_automobile_data.csv",
    index=False
)

print("\n7. CLEANED DATASET EXPORTED SUCCESSFULLY")


# ------------------------------------------------------------
# 8. FINAL DATASET SUMMARY
# ------------------------------------------------------------

print("\n8. FINAL DATASET SUMMARY")

print("\nDATASET DIMENSIONS:")

print(df_encoded.shape)

print("\nDATASET INFORMATION:")

df_encoded.info()

print("\nFINAL DATASET:")

print(df_encoded.head())

print("\nMISSING VALUES IN FINAL DATASET:")

print(df_encoded.isnull().sum())

print("\n" + "=" * 65)

print("DATA PREPROCESSING COMPLETED SUCCESSFULLY!")

print("=" * 65)
