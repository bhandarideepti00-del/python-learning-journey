
# ============================================================
# MODULE 4: ADVANCED VISUALIZATION TOOLS
# TOPIC 4: REGRESSION PLOTS
# ============================================================

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# ------------------------------------------------------------
# 1. Creating sample data
# ------------------------------------------------------------

# Relationship between study hours and examination marks

data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Marks": [35, 40, 45, 50, 55, 65, 68, 75, 85, 92]
}

df = pd.DataFrame(data)

print("Student Performance Dataset")
print(df)

sns.set_theme(style="whitegrid")

# ------------------------------------------------------------
# 2. Basic Regression Plot
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

sns.regplot(
    data=df,
    x="Study_Hours",
    y="Marks"
)

plt.title("Study Hours vs Marks - Regression Plot")
plt.xlabel("Study Hours")
plt.ylabel("Examination Marks")
plt.show()

# The scatter points represent actual observations.
# The regression line represents the fitted linear trend.
# The shaded region represents the confidence interval.

# ------------------------------------------------------------
# 3. Customizing the Regression Plot
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

sns.regplot(
    data=df,
    x="Study_Hours",
    y="Marks",
    color="green",
    marker="o",
    ci=95,
    scatter_kws={"s": 80, "alpha": 0.7},
    line_kws={"color": "red", "linewidth": 2}
)

plt.title("Customized Regression Plot")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()

# ci=95 specifies a 95% confidence interval.
# scatter_kws customizes the scatter points.
# line_kws customizes the regression line.

# ------------------------------------------------------------
# 4. Regression Plot without Confidence Interval
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

sns.regplot(
    data=df,
    x="Study_Hours",
    y="Marks",
    ci=None
)

plt.title("Regression Plot without Confidence Interval")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()

# ci=None removes the shaded confidence interval.

# ------------------------------------------------------------
# 5. Regression Plot with a Polynomial Fit
# ------------------------------------------------------------

# order=2 fits a quadratic relationship instead of
# a straight-line relationship.

plt.figure(figsize=(8, 5))

sns.regplot(
    data=df,
    x="Study_Hours",
    y="Marks",
    order=2,
    ci=None
)

plt.title("Polynomial Regression Plot")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()

# Polynomial regression can represent curved relationships.
# Higher polynomial degrees can overfit the data.

# ------------------------------------------------------------
# 6. Residual Plot
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

sns.residplot(
    data=df,
    x="Study_Hours",
    y="Marks"
)

plt.title("Residual Plot")
plt.xlabel("Study Hours")
plt.ylabel("Residuals")
plt.show()

# Residual = Actual value - Predicted value.
# Residual plots help examine how well a regression model fits.

# ------------------------------------------------------------
# 7. Calculating Correlation
# ------------------------------------------------------------

correlation = df["Study_Hours"].corr(df["Marks"])

print("\nPearson Correlation:", round(correlation, 3))

# Correlation ranges from -1 to +1.
# A value close to +1 indicates a strong positive
# linear relationship.

# ------------------------------------------------------------
# 8. Calculating a Simple Linear Regression
# ------------------------------------------------------------

slope, intercept = np.polyfit(
    df["Study_Hours"],
    df["Marks"],
    1
)

print("\nLinear Regression Equation")
print("--------------------------")

print(f"Marks = {intercept:.2f} + {slope:.2f} * Study_Hours")

# Predicting marks for 6 hours of study
study_hours = 6

predicted_marks = intercept + slope * study_hours

print(
    f"Predicted marks for {study_hours} study hours:",
    round(predicted_marks, 2)
)

# ------------------------------------------------------------
# END OF REGRESSION PLOTS
# ============================================================
