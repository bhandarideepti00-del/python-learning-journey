
# ============================================================
# MODULE 2: HISTOGRAMS
# ============================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ------------------------------------------------------------
# 1. INTRODUCTION TO HISTOGRAMS
# ------------------------------------------------------------

# A histogram represents the frequency distribution
# of continuous numerical data.
#
# It groups values into intervals called BINS.
#
# The height of each bar represents the frequency
# of observations within that interval.


# ------------------------------------------------------------
# 2. CREATING SAMPLE DATA
# ------------------------------------------------------------

# Examination marks of 30 students.

marks = [
    45, 50, 55, 60, 65, 70, 75, 80, 85, 90,
    48, 52, 58, 62, 67, 72, 77, 82, 87, 92,
    40, 54, 59, 64, 69, 74, 79, 84, 89, 95
]

print("Examination Marks:")
print(marks)


# ------------------------------------------------------------
# 3. CREATING A BASIC HISTOGRAM
# ------------------------------------------------------------

plt.figure(figsize=(9, 5))

plt.hist(
    marks,
    bins=5,
    edgecolor="black"
)

plt.title("Distribution of Examination Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 4. UNDERSTANDING BINS
# ------------------------------------------------------------

# bins determine how the numerical values are grouped.
#
# A smaller number of bins produces broader intervals.
# A larger number of bins produces narrower intervals.

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Histogram with 5 bins.
axes[0].hist(
    marks,
    bins=5,
    edgecolor="black"
)

axes[0].set_title("Histogram with 5 Bins")
axes[0].set_xlabel("Marks")
axes[0].set_ylabel("Frequency")

# Histogram with 10 bins.
axes[1].hist(
    marks,
    bins=10,
    edgecolor="black"
)

axes[1].set_title("Histogram with 10 Bins")
axes[1].set_xlabel("Marks")
axes[1].set_ylabel("Frequency")

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 5. CUSTOMIZING A HISTOGRAM
# ------------------------------------------------------------

plt.figure(figsize=(9, 5))

plt.hist(
    marks,
    bins=8,
    color="skyblue",
    edgecolor="black",
    alpha=0.8
)

plt.title("Customized Examination Marks Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")

plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 6. USING NUMPY TO CALCULATE FREQUENCIES
# ------------------------------------------------------------

# np.histogram() calculates frequencies and bin edges.
#
# It returns two arrays:
# 1. counts: Number of values in each bin.
# 2. bin_edges: Boundaries of the bins.

counts, bin_edges = np.histogram(marks, bins=5)

print("\nHistogram Frequencies:")
print(counts)

print("\nBin Edges:")
print(bin_edges)

for i in range(len(counts)):
    print(
        f"Interval {bin_edges[i]:.1f} to "
        f"{bin_edges[i + 1]:.1f}: "
        f"{counts[i]} students"
    )


# ------------------------------------------------------------
# 7. HISTOGRAM USING PANDAS
# ------------------------------------------------------------

# Pandas Series can also generate histograms.

marks_series = pd.Series(marks)

marks_series.plot(
    kind="hist",
    bins=8,
    edgecolor="black",
    figsize=(9, 5)
)

plt.title("Histogram Using Pandas")
plt.xlabel("Marks")
plt.ylabel("Frequency")

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 8. HISTOGRAM VS BAR CHART
# ------------------------------------------------------------

# Histogram:
# - Used for numerical data.
# - Values are grouped into intervals.
# - Bars generally touch each other.
#
# Bar Chart:
# - Used for categorical data.
# - Each bar represents a category.
# - Bars generally have spaces between them.


print("\nHistogram examples completed!")
