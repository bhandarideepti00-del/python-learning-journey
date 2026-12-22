
# ============================================================
# MODULE 3: SPECIALIZED VISUALIZATION TOOLS
# TOPIC 3: SCATTER PLOTS
# ============================================================

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ------------------------------------------------------------
# 1. Creating sample data
# ------------------------------------------------------------

# Hours studied and examination marks
hours_studied = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

marks = [35, 40, 45, 50, 55, 65, 68, 75, 85, 92]

# ------------------------------------------------------------
# 2. Basic Scatter Plot
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

plt.scatter(hours_studied, marks)

plt.title("Study Hours vs Examination Marks")
plt.xlabel("Hours Studied")
plt.ylabel("Examination Marks")
plt.show()

# Each dot represents one observation.

# ------------------------------------------------------------
# 3. Customized Scatter Plot
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

plt.scatter(
    hours_studied,
    marks,
    color="blue",
    marker="o",
    s=100,
    alpha=0.7,
    edgecolors="black"
)

plt.title("Customized Scatter Plot")
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

# s controls marker size.
# alpha controls transparency.
# marker controls the shape of points.

# ------------------------------------------------------------
# 4. Scatter Plot with a Negative Relationship
# ------------------------------------------------------------

# Example: Distance from destination vs remaining fuel
distance = [1, 2, 3, 4, 5, 6, 7, 8]
remaining_fuel = [95, 85, 78, 70, 60, 52, 42, 30]

plt.figure(figsize=(8, 5))

plt.scatter(distance, remaining_fuel)

plt.title("Distance vs Remaining Fuel")
plt.xlabel("Distance Travelled")
plt.ylabel("Remaining Fuel (%)")
plt.show()

# This example shows a negative relationship.

# ------------------------------------------------------------
# 5. Understanding Correlation
# ------------------------------------------------------------

positive_correlation = np.corrcoef(
    hours_studied, marks
)[0, 1]

negative_correlation = np.corrcoef(
    distance, remaining_fuel
)[0, 1]

print("Positive Example Correlation:", positive_correlation)
print("Negative Example Correlation:", negative_correlation)

# Correlation ranges from -1 to +1.
# +1: Perfect positive linear correlation.
# -1: Perfect negative linear correlation.
#  0: No linear correlation.

# ------------------------------------------------------------
# 6. Scatter Plot with a Trend Line
# ------------------------------------------------------------

# Calculate a straight-line fit
slope, intercept = np.polyfit(
    hours_studied,
    marks,
    1
)

predicted_marks = (
    slope * np.array(hours_studied) + intercept
)

plt.figure(figsize=(8, 5))

plt.scatter(
    hours_studied,
    marks,
    label="Actual Observations"
)

plt.plot(
    hours_studied,
    predicted_marks,
    color="red",
    label="Trend Line"
)

plt.title("Study Hours vs Marks with Trend Line")
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.legend()
plt.grid(True)
plt.show()

# ------------------------------------------------------------
# 7. Scatter Plot using Pandas
# ------------------------------------------------------------

df = pd.DataFrame({
    "Study Hours": hours_studied,
    "Marks": marks
})

df.plot(
    kind="scatter",
    x="Study Hours",
    y="Marks",
    figsize=(8, 5),
    title="Scatter Plot using Pandas"
)

plt.show()

# ------------------------------------------------------------
# END OF SCATTER PLOTS
# ============================================================
