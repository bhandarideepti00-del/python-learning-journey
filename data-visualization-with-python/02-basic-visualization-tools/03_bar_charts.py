
# ============================================================
# MODULE 2: BAR CHARTS
# ============================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ------------------------------------------------------------
# 1. INTRODUCTION TO BAR CHARTS
# ------------------------------------------------------------

# A bar chart represents categorical data using rectangular bars.
#
# The height or length of each bar represents its value.
#
# Bar charts are useful for:
# - Comparing different categories.
# - Comparing sales across products.
# - Comparing marks across subjects.
# - Comparing values across different groups.


# ------------------------------------------------------------
# 2. CREATING A BASIC VERTICAL BAR CHART
# ------------------------------------------------------------

subjects = ["Math", "Physics", "Computer", "English"]

marks = [85, 78, 92, 88]

plt.figure(figsize=(9, 5))

plt.bar(
    subjects,
    marks,
    color="skyblue",
    edgecolor="black"
)

plt.title("Student Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 3. ADDING VALUE LABELS TO BARS
# ------------------------------------------------------------

plt.figure(figsize=(9, 5))

bars = plt.bar(
    subjects,
    marks,
    color="lightgreen",
    edgecolor="black"
)

# Display the numerical value above each bar.
plt.bar_label(bars, padding=3)

plt.title("Student Marks with Value Labels")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 4. CREATING A HORIZONTAL BAR CHART
# ------------------------------------------------------------

# barh() creates horizontal bars.
#
# Horizontal bar charts are useful when category names
# are long or when there are many categories.

plt.figure(figsize=(9, 5))

plt.barh(
    subjects,
    marks,
    color="orange",
    edgecolor="black"
)

plt.title("Horizontal Bar Chart of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Subjects")

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 5. COMPARING TWO GROUPS USING GROUPED BAR CHARTS
# ------------------------------------------------------------

# Compare marks obtained by two students.

student_a = [85, 78, 92, 88]
student_b = [75, 90, 84, 80]

x = np.arange(len(subjects))

# Width of each bar.
width = 0.35

plt.figure(figsize=(10, 5))

plt.bar(
    x - width / 2,
    student_a,
    width,
    label="Student A"
)

plt.bar(
    x + width / 2,
    student_b,
    width,
    label="Student B"
)

plt.title("Comparison of Student Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.xticks(x, subjects)
plt.legend()

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 6. CREATING A STACKED BAR CHART
# ------------------------------------------------------------

# A stacked bar chart displays multiple values
# within a single bar.
#
# The bottom portion represents one category.
# The upper portion represents another category.

theory_marks = [40, 35, 45, 38]
practical_marks = [45, 43, 47, 50]

plt.figure(figsize=(9, 5))

plt.bar(
    subjects,
    theory_marks,
    label="Theory"
)

plt.bar(
    subjects,
    practical_marks,
    bottom=theory_marks,
    label="Practical"
)

plt.title("Stacked Bar Chart of Subject Marks")
plt.xlabel("Subjects")
plt.ylabel("Total Marks")

plt.legend()

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 7. BAR CHART USING PANDAS
# ------------------------------------------------------------

# Pandas can generate bar charts directly from DataFrames.

sales_data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Monitor"],
    "Sales": [120, 200, 90, 150]
}

df = pd.DataFrame(sales_data)

df.plot(
    x="Product",
    y="Sales",
    kind="bar",
    color="steelblue",
    figsize=(9, 5),
    legend=False
)

plt.title("Product Sales Comparison")
plt.xlabel("Products")
plt.ylabel("Number of Units Sold")

plt.xticks(rotation=0)

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 8. COMPARING BAR CHARTS AND HISTOGRAMS
# ------------------------------------------------------------

# Bar Chart:
# - Represents categorical data.
# - Bars generally have gaps.
# - Categories are usually distinct.
#
# Histogram:
# - Represents numerical distributions.
# - Bars generally touch each other.
# - Each bar represents a numerical interval.


print("\nBar chart examples completed!")
