
# ============================================================
# MODULE 3: EXPLORATORY DATA ANALYSIS (EDA)
# DATA ANALYSIS WITH PYTHON
# ============================================================

# Import required libraries.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from scipy import stats


print("=" * 70)
print("MODULE 3: EXPLORATORY DATA ANALYSIS")
print("=" * 70)


# ------------------------------------------------------------
# 1. CREATING AND UNDERSTANDING THE DATASET
# ------------------------------------------------------------

# We will generate a synthetic automobile dataset.
#
# Our main analytical question:
# Which automobile characteristics have the strongest
# relationship with car price?

np.random.seed(42)

number_of_cars = 90

drive_wheels = np.random.choice(
    ["fwd", "rwd", "4wd"],
    size=number_of_cars,
    p=[0.45, 0.35, 0.20]
)

horsepower = np.random.randint(
    60, 220, size=number_of_cars
)

engine_size = np.random.uniform(
    1.0, 4.0, size=number_of_cars
)

curb_weight = np.random.randint(
    1500, 3500, size=number_of_cars
)

# Assign a price premium based on drive-wheel category.

drive_wheel_premium = {
    "fwd": 0,
    "rwd": 4000,
    "4wd": 6500
}

premium = np.array([
    drive_wheel_premium[wheel]
    for wheel in drive_wheels
])

# Generate prices using automobile characteristics
# and some random variation.

noise = np.random.normal(
    loc=0, scale=2500, size=number_of_cars
)

price = (
    5000
    + horsepower * 100
    + engine_size * 3000
    + curb_weight * 2
    + premium
    + noise
)

# Create a Pandas DataFrame.

df = pd.DataFrame({
    "drive_wheels": drive_wheels,
    "horsepower": horsepower,
    "engine_size": engine_size.round(2),
    "curb_weight": curb_weight,
    "price": price.round(2)
})

# Export the dataset.

df.to_csv("automobile_eda_dataset.csv", index=False)

print("\n1. FIRST FIVE ROWS")

print(df.head())

print("\nDATASET DIMENSIONS")

print(df.shape)

print("\nDATASET INFORMATION")

df.info()

print("\nMISSING VALUES")

print(df.isnull().sum())


# ------------------------------------------------------------
# 2. EXPLORATORY DATA ANALYSIS
# ------------------------------------------------------------

# EDA helps us understand the structure and characteristics
# of a dataset before building statistical or ML models.

print("\n2. EXPLORATORY DATA ANALYSIS")

print("\nNUMERICAL COLUMN SUMMARY")

print(df.describe())

print("\nCATEGORICAL COLUMN SUMMARY")

print(df["drive_wheels"].describe())

print("\nDRIVE-WHEEL CATEGORY COUNTS")

print(df["drive_wheels"].value_counts())

# Identify the average price.

print("\nAVERAGE CAR PRICE")

print(df["price"].mean())

# Identify the most expensive and least expensive cars.

print("\nHIGHEST CAR PRICE")

print(df["price"].max())

print("\nLOWEST CAR PRICE")

print(df["price"].min())


# ------------------------------------------------------------
# 3. DESCRIPTIVE STATISTICS
# ------------------------------------------------------------

print("\n3. DESCRIPTIVE STATISTICS")

# Measures of central tendency.

print("\nMEAN")

print(df["price"].mean())

print("\nMEDIAN")

print(df["price"].median())

print("\nMODE")

print(df["drive_wheels"].mode())

# Measures of dispersion.

print("\nRANGE")

price_range = df["price"].max() - df["price"].min()

print(price_range)

print("\nVARIANCE")

print(df["price"].var())

print("\nSTANDARD DEVIATION")

print(df["price"].std())

# Quartiles.

print("\nQUARTILES")

print(df["price"].quantile([0.25, 0.50, 0.75]))

# Interquartile range.

Q1 = df["price"].quantile(0.25)

Q3 = df["price"].quantile(0.75)

IQR = Q3 - Q1

print("\nINTERQUARTILE RANGE")

print(IQR)

# Visualize the price distribution.

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="price",
    kde=True
)

plt.title("Distribution of Automobile Prices")

plt.xlabel("Price")

plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("01_price_distribution.png")

plt.show()


# ------------------------------------------------------------
# 4. GROUPBY IN PYTHON
# ------------------------------------------------------------

print("\n4. GROUPBY ANALYSIS")

# Group automobiles according to drive-wheel type.

grouped = df.groupby("drive_wheels")

# Calculate the average price of each group.

print("\nAVERAGE PRICE BY DRIVE-WHEEL TYPE")

print(grouped["price"].mean())

# Calculate multiple statistics for each group.

print("\nGROUP-WISE STATISTICAL SUMMARY")

group_summary = grouped.agg({
    "price": ["mean", "min", "max", "count"],
    "horsepower": ["mean", "min", "max"],
    "engine_size": "mean"
})

print(group_summary)

# Create a pivot table.

print("\nPIVOT TABLE")

pivot = pd.pivot_table(
    df,
    values="price",
    index="drive_wheels",
    aggfunc="mean"
)

print(pivot)

# Visualize price differences across drive-wheel groups.

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="drive_wheels",
    y="price"
)

plt.title("Automobile Price by Drive-Wheel Type")

plt.xlabel("Drive-Wheel Type")

plt.ylabel("Price")

plt.tight_layout()

plt.savefig("02_price_by_drive_wheels.png")

plt.show()


# ------------------------------------------------------------
# 5. ANALYSIS OF VARIANCE (ANOVA)
# ------------------------------------------------------------

print("\n5. ANALYSIS OF VARIANCE (ANOVA)")

# ANOVA tests whether the means of multiple groups
# are statistically different.
#
# Null Hypothesis (H0):
# The mean prices of all drive-wheel groups are equal.
#
# Alternative Hypothesis (H1):
# At least one group has a different mean price.
#
# Significance level = 0.05

# Separate the price observations by drive-wheel category.

fwd_prices = df.loc[
    df["drive_wheels"] == "fwd", "price"
]

rwd_prices = df.loc[
    df["drive_wheels"] == "rwd", "price"
]

fourwd_prices = df.loc[
    df["drive_wheels"] == "4wd", "price"
]

# Perform one-way ANOVA.

f_statistic, p_value = stats.f_oneway(
    fwd_prices,
    rwd_prices,
    fourwd_prices
)

print("\nANOVA RESULTS")

print("F-statistic:", f_statistic)

print("P-value:", p_value)

alpha = 0.05

if p_value < alpha:

    print("\nReject the null hypothesis.")

    print(
        "There is statistically significant evidence "
        "that at least one group mean differs."
    )

else:

    print("\nFail to reject the null hypothesis.")

    print(
        "There is insufficient evidence of a difference "
        "among the group means."
    )


# ------------------------------------------------------------
# 6. CORRELATION
# ------------------------------------------------------------

print("\n6. CORRELATION ANALYSIS")

# Correlation measures the direction and strength
# of a linear relationship between two numerical variables.
#
# Positive correlation:
# Both variables tend to increase together.
#
# Negative correlation:
# One variable tends to decrease as the other increases.
#
# Weak or zero correlation:
# Little or no linear relationship.

# Select numerical columns.

numerical_df = df[
    [
        "horsepower",
        "engine_size",
        "curb_weight",
        "price"
    ]
]

# Calculate the Pearson correlation matrix.

correlation_matrix = numerical_df.corr(
    method="pearson"
)

print("\nCORRELATION MATRIX")

print(correlation_matrix)

# Visualize correlations using a heatmap.

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Automobile Feature Correlation Heatmap")

plt.tight_layout()

plt.savefig("04_correlation_heatmap.png")

plt.show()


# ------------------------------------------------------------
# 7. CORRELATION - STATISTICS
# ------------------------------------------------------------

print("\n7. CORRELATION STATISTICAL TESTING")

# Pearson correlation test returns:
# 1. Pearson correlation coefficient (r)
# 2. P-value
#
# Correlation coefficient:
# r = +1 means perfect positive linear correlation.
# r = -1 means perfect negative linear correlation.
# r =  0 means no linear correlation.
#
# P-value:
# Helps assess whether the observed correlation
# is statistically significant.

# Test the relationship between horsepower and price.

r_value, p_value = stats.pearsonr(
    df["horsepower"],
    df["price"]
)

print("\nHORSEPOWER AND PRICE")

print("Pearson correlation coefficient:", r_value)

print("P-value:", p_value)

if p_value < 0.05:

    print("The correlation is statistically significant.")

else:

    print("The correlation is not statistically significant.")


# Test the relationship between engine size and price.

r_value_engine, p_value_engine = stats.pearsonr(
    df["engine_size"],
    df["price"]
)

print("\nENGINE SIZE AND PRICE")

print("Pearson correlation coefficient:", r_value_engine)

print("P-value:", p_value_engine)


# ------------------------------------------------------------
# 8. SCATTER PLOT: HORSEPOWER VS PRICE
# ------------------------------------------------------------

print("\n8. VISUALIZING THE RELATIONSHIP")

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="horsepower",
    y="price",
    hue="drive_wheels"
)

plt.title("Horsepower vs Automobile Price")

plt.xlabel("Horsepower")

plt.ylabel("Price")

plt.tight_layout()

plt.savefig("03_horsepower_vs_price.png")

plt.show()


# ------------------------------------------------------------
# 9. FINAL SUMMARY
# ------------------------------------------------------------

print("\n" + "=" * 70)

print("EXPLORATORY DATA ANALYSIS SUMMARY")

print("=" * 70)

print("Total automobiles analyzed:", len(df))

print("Average automobile price:", round(df["price"].mean(), 2))

print("Highest automobile price:", round(df["price"].max(), 2))

print("Lowest automobile price:", round(df["price"].min(), 2))

print("Horsepower-price correlation:", round(r_value, 3))

print("ANOVA F-statistic:", round(f_statistic, 3))

print("ANOVA p-value:", round(p_value, 5))

print("\nEDA COMPLETED SUCCESSFULLY!")

print("=" * 70)
