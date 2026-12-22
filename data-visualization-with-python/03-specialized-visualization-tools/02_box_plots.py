
# ============================================================
# MODULE 3: SPECIALIZED VISUALIZATION TOOLS
# TOPIC 2: BOX PLOTS
# ============================================================

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ------------------------------------------------------------
# 1. Creating sample data
# ------------------------------------------------------------

# Examination marks of three classes
class_a = [45, 50, 55, 60, 65, 70, 75, 80, 85]
class_b = [40, 45, 48, 52, 55, 58, 60, 62, 65]
class_c = [50, 55, 60, 65, 70, 75, 80, 85, 100]

# ------------------------------------------------------------
# 2. Basic Box Plot
# ------------------------------------------------------------

plt.figure(figsize=(7, 5))

plt.boxplot(class_a)

plt.title("Box Plot of Class A Marks")
plt.ylabel("Marks")
plt.show()

# ------------------------------------------------------------
# 3. Box Plot for Multiple Datasets
# ------------------------------------------------------------

plt.figure(figsize=(8, 6))

plt.boxplot(
    [class_a, class_b, class_c],
    tick_labels=["Class A", "Class B", "Class C"]
)

plt.title("Comparison of Examination Marks")
plt.ylabel("Marks")
plt.grid(axis="y")
plt.show()

# ------------------------------------------------------------
# 4. Understanding Quartiles
# ------------------------------------------------------------

data = np.array(class_a)

q1 = np.percentile(data, 25)
median = np.percentile(data, 50)
q3 = np.percentile(data, 75)

minimum = np.min(data)
maximum = np.max(data)

print("Five-Number Summary")
print("-------------------")
print("Minimum:", minimum)
print("First Quartile (Q1):", q1)
print("Median (Q2):", median)
print("Third Quartile (Q3):", q3)
print("Maximum:", maximum)

# Interquartile Range (IQR)
iqr = q3 - q1

print("Interquartile Range:", iqr)

# ------------------------------------------------------------
# 5. Detecting Potential Outliers
# ------------------------------------------------------------

lower_limit = q1 - 1.5 * iqr
upper_limit = q3 + 1.5 * iqr

outliers = data[
    (data < lower_limit) | (data > upper_limit)
]

print("\nPotential Outliers:", outliers)

# Values outside the 1.5*IQR fences are potential outliers.

# ------------------------------------------------------------
# 6. Box Plot with Outlier Visualization
# ------------------------------------------------------------

data_with_outlier = [45, 50, 55, 60, 65, 70, 75, 80, 150]

plt.figure(figsize=(7, 5))

plt.boxplot(
    data_with_outlier,
    patch_artist=True,
    showmeans=True
)

plt.title("Box Plot with Potential Outlier")
plt.ylabel("Marks")
plt.show()

# ------------------------------------------------------------
# 7. Box Plot using Pandas
# ------------------------------------------------------------

df = pd.DataFrame({
    "Class A": class_a,
    "Class B": class_b,
    "Class C": class_c
})

df.plot(
    kind="box",
    figsize=(8, 6),
    grid=True
)

plt.title("Box Plot using Pandas")
plt.ylabel("Marks")
plt.show()

# ------------------------------------------------------------
# END OF BOX PLOTS
# ============================================================
