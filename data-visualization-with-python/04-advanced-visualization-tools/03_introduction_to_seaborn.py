
# ============================================================
# MODULE 4: ADVANCED VISUALIZATION TOOLS
# TOPIC 3: INTRODUCTION TO SEABORN
# ============================================================

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# ------------------------------------------------------------
# 1. Creating a sample dataset
# ------------------------------------------------------------

data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Marks": [35, 40, 45, 50, 55, 65, 68, 75, 85, 92],
    "Sleep_Hours": [8, 7, 8, 6, 7, 6, 7, 8, 6, 7],
    "Class": [
        "A", "A", "B", "B", "A",
        "B", "A", "B", "A", "B"
    ]
}

df = pd.DataFrame(data)

print("Sample Dataset")
print(df)

# ------------------------------------------------------------
# 2. Understanding Seaborn
# ------------------------------------------------------------

print("\nSeaborn Version:", sns.__version__)

# Seaborn is built on top of Matplotlib.
# It provides high-level functions for statistical plots.

# ------------------------------------------------------------
# 3. Setting a Seaborn Theme
# ------------------------------------------------------------

sns.set_theme(style="whitegrid")

# Available themes include:
# darkgrid, whitegrid, dark, white and ticks.

# ------------------------------------------------------------
# 4. Scatter Plot using Seaborn
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Study_Hours",
    y="Marks"
)

plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()

# ------------------------------------------------------------
# 5. Bar Plot using Seaborn
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="Class",
    y="Marks",
    errorbar=None
)

plt.title("Average Marks by Class")
plt.show()

# barplot calculates an aggregate statistic (mean by default).

# ------------------------------------------------------------
# 6. Histogram using Seaborn
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="Marks",
    bins=5,
    kde=True
)

plt.title("Distribution of Examination Marks")
plt.show()

# kde=True adds a smooth density curve.

# ------------------------------------------------------------
# 7. Box Plot using Seaborn
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="Class",
    y="Marks"
)

plt.title("Marks Distribution by Class")
plt.show()

# ------------------------------------------------------------
# 8. Pair Plot
# ------------------------------------------------------------

sns.pairplot(
    df,
    vars=["Study_Hours", "Marks", "Sleep_Hours"],
    hue="Class"
)

plt.suptitle("Pair Plot of Student Data", y=1.02)
plt.show()

# A pair plot shows relationships between multiple
# numerical variables in one figure.

# ------------------------------------------------------------
# END OF INTRODUCTION TO SEABORN
# ============================================================
