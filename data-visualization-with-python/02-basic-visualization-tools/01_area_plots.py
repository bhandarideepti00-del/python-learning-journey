
# ============================================================
# MODULE 2: AREA PLOTS
# ============================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ------------------------------------------------------------
# 1. INTRODUCTION TO AREA PLOTS
# ------------------------------------------------------------

# An area plot is similar to a line plot.
# However, the area below the line is filled with color.
#
# Area plots are useful for:
# - Showing trends over time.
# - Visualizing cumulative quantities.
# - Comparing contributions of multiple categories.


# ------------------------------------------------------------
# 2. CREATING A BASIC AREA PLOT
# ------------------------------------------------------------

years = [2018, 2019, 2020, 2021, 2022, 2023]

sales = [100, 120, 150, 130, 180, 220]

plt.figure(figsize=(9, 5))

plt.fill_between(
    years,
    sales,
    alpha=0.4,
    color="skyblue",
    label="Sales"
)

# Draw the boundary line.
plt.plot(years, sales, color="blue", marker="o")

plt.title("Annual Sales Area Plot")
plt.xlabel("Year")
plt.ylabel("Sales (Units)")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 3. CREATING AN AREA PLOT USING PANDAS
# ------------------------------------------------------------

# Pandas DataFrame provides a convenient plot() method.
# kind="area" creates an area plot.

data = {
    "Year": years,
    "Product A": [100, 120, 150, 130, 180, 220]
}

df = pd.DataFrame(data)

df.plot(
    x="Year",
    kind="area",
    alpha=0.5,
    figsize=(9, 5)
)

plt.title("Product A Sales Over Time")
plt.xlabel("Year")
plt.ylabel("Sales")

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 4. INTRODUCTION TO STACKED AREA PLOTS
# ------------------------------------------------------------

# A stacked area plot displays multiple datasets.
# Each dataset is stacked on top of the previous one.
#
# It helps us understand the contribution of each category
# to the overall total.

product_data = {
    "Year": years,
    "Product A": [100, 120, 150, 130, 180, 220],
    "Product B": [80, 90, 100, 120, 140, 160],
    "Product C": [50, 60, 70, 80, 100, 120]
}

df_products = pd.DataFrame(product_data)

df_products.set_index("Year", inplace=True)

df_products.plot(
    kind="area",
    stacked=True,
    alpha=0.5,
    figsize=(10, 6)
)

plt.title("Stacked Area Plot of Product Sales")
plt.xlabel("Year")
plt.ylabel("Sales")

plt.legend(title="Products")
plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 5. COMPARING STACKED AND UNSTACKED AREA PLOTS
# ------------------------------------------------------------

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Unstacked area plot.
df_products.plot(
    kind="area",
    stacked=False,
    alpha=0.3,
    ax=axes[0]
)

axes[0].set_title("Unstacked Area Plot")
axes[0].set_xlabel("Year")
axes[0].set_ylabel("Sales")

# Stacked area plot.
df_products.plot(
    kind="area",
    stacked=True,
    alpha=0.5,
    ax=axes[1]
)

axes[1].set_title("Stacked Area Plot")
axes[1].set_xlabel("Year")
axes[1].set_ylabel("Total Sales")

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 6. USING NUMPY TO GENERATE AREA PLOT DATA
# ------------------------------------------------------------

x = np.arange(1, 11)

y1 = x * 2
y2 = x * 3

plt.figure(figsize=(9, 5))

plt.stackplot(
    x,
    y1,
    y2,
    labels=["Category A", "Category B"],
    alpha=0.6
)

plt.title("Stacked Area Plot Using Matplotlib")
plt.xlabel("X Values")
plt.ylabel("Values")

plt.legend(loc="upper left")
plt.grid(True)

plt.tight_layout()
plt.show()


print("Area plot examples completed!")
