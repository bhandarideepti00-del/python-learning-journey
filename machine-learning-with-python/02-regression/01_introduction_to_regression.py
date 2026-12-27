
# ============================================================
# Module 2: Regression
# File 1: Introduction to Regression
# ============================================================

# Import NumPy for numerical calculations.
import numpy as np

# Import Pandas to create and display a dataset.
import pandas as pd


# ------------------------------------------------------------
# 1. Create a sample dataset
# ------------------------------------------------------------

# Study hours represent the independent variable (X).
# Exam scores represent the dependent variable (Y).

data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6],
    "Exam_Score": [35, 40, 50, 55, 65, 70]
}

# Convert the dictionary into a Pandas DataFrame.
df = pd.DataFrame(data)

print("REGRESSION DATASET")
print(df)


# ------------------------------------------------------------
# 2. Identify independent and dependent variables
# ------------------------------------------------------------

# Independent variable (X): Study hours.
X = df["Study_Hours"]

# Dependent variable (Y): Examination score.
Y = df["Exam_Score"]

print("\nIndependent Variable (X):")
print(X.tolist())

print("\nDependent Variable (Y):")
print(Y.tolist())


# ------------------------------------------------------------
# 3. Calculate a simple example of a regression equation
# ------------------------------------------------------------

# For demonstration, we use a manually selected slope and
# intercept. These values are not trained model coefficients.

slope = 7
intercept = 28

# Apply the regression equation:
# Predicted Y = Intercept + (Slope * X)

predicted_scores = intercept + slope * X

print("\nPREDICTED EXAM SCORES")
print(predicted_scores.tolist())


# ------------------------------------------------------------
# 4. Calculate residuals
# ------------------------------------------------------------

# A residual is the difference between an actual value
# and its corresponding predicted value.

residuals = Y - predicted_scores

# Store actual values, predicted values and residuals together.
results = pd.DataFrame({
    "Actual_Score": Y,
    "Predicted_Score": predicted_scores,
    "Residual": residuals
})

print("\nACTUAL VS PREDICTED VALUES")
print(results)


# ------------------------------------------------------------
# 5. Calculate the Mean Absolute Error manually
# ------------------------------------------------------------

# MAE is the average absolute difference between actual
# and predicted values.

mae = np.mean(np.abs(residuals))

print("\nMean Absolute Error:", mae)


# ------------------------------------------------------------
# 6. Calculate the Mean Squared Error manually
# ------------------------------------------------------------

# MSE is the average of the squared residuals.
# Squaring makes larger errors contribute more heavily.

mse = np.mean(residuals ** 2)

print("Mean Squared Error:", mse)


# ------------------------------------------------------------
# 7. Understand the relationship between variables
# ------------------------------------------------------------

# Calculate the correlation between study hours and scores.
# Correlation describes the strength and direction of a
# linear association, but does not establish causation.

correlation = df["Study_Hours"].corr(df["Exam_Score"])

print("\nCorrelation between study hours and exam scores:")
print(correlation)
