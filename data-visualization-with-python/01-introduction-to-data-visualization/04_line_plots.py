
# ============================================================
# MODULE 1: LINE PLOTS
# ============================================================

import matplotlib.pyplot as plt
import pandas as pd


# ------------------------------------------------------------
# 1. INTRODUCTION TO LINE PLOTS
# ------------------------------------------------------------

# A line plot connects data points using straight lines.
# It is commonly used to visualize trends over time.

months = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug"
]

sales = [12000, 15000, 13500, 18000,
         22000, 20000, 25000, 28000]


# ------------------------------------------------------------
# 2. CREATING A BASIC LINE PLOT
# ------------------------------------------------------------

plt.figure(figsize=(10, 5))

plt.plot(months, sales)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (Rs.)")

plt.grid(True)

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 3. CUSTOMIZING A LINE PLOT
# ------------------------------------------------------------

plt.figure(figsize=(10, 5))

plt.plot(
    months,
    sales,
    color="blue",
    marker="o",
    linestyle="-",
    linewidth=2,
    markersize=7,
    label="Monthly Sales"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (Rs.)")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 4. COMPARING MULTIPLE LINE PLOTS
# ------------------------------------------------------------

# We can plot multiple lines on the same axes
# to compare different datasets.

product_a_sales = [10000, 12000, 15000, 17000,
                   19000, 22000, 24000, 26000]

product_b_sales = [8000, 9000, 11000, 13000,
                   15000, 14000, 18000, 20000]

plt.figure(figsize=(10, 5))

plt.plot(
    months,
    product_a_sales,
    marker="o",
    label="Product A"
)

plt.plot(
    months,
    product_b_sales,
    marker="s",
    label="Product B"
)

plt.title("Sales Comparison: Product A vs Product B")
plt.xlabel("Month")
plt.ylabel("Sales (Rs.)")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 5. WORKING WITH PANDAS DATAFRAME
# ------------------------------------------------------------

# Pandas makes it easier to organize data in rows and columns.

data = {
    "Year": [2019, 2020, 2021, 2022, 2023, 2024],
    "Visitors": [1200, 1500, 1800, 1700, 2300, 2800]
}

df = pd.DataFrame(data)

print("\nVisitors Dataset")
print(df)


# ------------------------------------------------------------
# 6. LINE PLOT USING PANDAS DATAFRAME
# ------------------------------------------------------------

# We can use DataFrame.plot() to create a line plot.
# Pandas uses Matplotlib as its plotting backend.

df.plot(
    x="Year",
    y="Visitors",
    kind="line",
    marker="o",
    color="green",
    figsize=(10, 5),
    legend=True
)

plt.title("Yearly Visitors Trend")
plt.xlabel("Year")
plt.ylabel("Number of Visitors")

plt.grid(True)

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 7. INTERPRETING LINE PLOTS
# ------------------------------------------------------------

# When interpreting a line plot, observe:
#
# 1. Overall direction:
#    Is the trend increasing, decreasing, or stable?
#
# 2. Peaks:
#    At which points does the value reach its maximum?
#
# 3. Troughs:
#    At which points does the value reach its minimum?
#
# 4. Fluctuations:
#    Are there sudden increases or decreases?
#
# 5. Comparisons:
#    How do multiple datasets behave over time?


print("\nLine plot analysis completed!")
