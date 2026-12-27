
# ============================================================
# MODULE 4 - MODEL DEVELOPMENT
# FILE 1: SIMPLE LINEAR REGRESSION
# ============================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# ------------------------------------------------------------
# 1. CREATE A SAMPLE AUTOMOBILE DATASET
# ------------------------------------------------------------

np.random.seed(42)

number_of_cars = 100

horsepower = np.random.randint(60, 220, number_of_cars)

engine_size = np.random.uniform(1.0, 4.0, number_of_cars)

curb_weight = np.random.randint(1500, 3500, number_of_cars)

highway_mpg = np.random.randint(18, 45, number_of_cars)

# Price is generated using multiple characteristics.
# In this first exercise, we only use horsepower as X.

price = (
    5000
    + horsepower * 180
    + engine_size * 2000
    + curb_weight * 1.5
    - highway_mpg * 100
    + np.random.normal(0, 2500, number_of_cars)
)

df = pd.DataFrame({
    "horsepower": horsepower,
    "engine_size": engine_size,
    "curb_weight": curb_weight,
    "highway_mpg": highway_mpg,
    "price": price.round(2)
})

print("FIRST FIVE ROWS")
print(df.head())


# ------------------------------------------------------------
# 2. DEFINE INDEPENDENT AND DEPENDENT VARIABLES
# ------------------------------------------------------------

# X: Independent variable (input feature).
# y: Dependent variable (target).

X = df[["horsepower"]]

y = df["price"]


# ------------------------------------------------------------
# 3. SPLIT DATA INTO TRAINING AND TESTING SETS
# ------------------------------------------------------------

# Training data is used to learn the relationship.
# Testing data is used to evaluate predictions on unseen rows.

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining observations:", len(X_train))
print("Testing observations:", len(X_test))


# ------------------------------------------------------------
# 4. CREATE AND TRAIN THE LINEAR REGRESSION MODEL
# ------------------------------------------------------------

model = LinearRegression()

# Learn the best-fitting straight line from training data.

model.fit(X_train, y_train)


# ------------------------------------------------------------
# 5. UNDERSTAND THE MODEL COEFFICIENTS
# ------------------------------------------------------------

# Simple linear regression:
# Predicted price = intercept + coefficient * horsepower

print("\nMODEL INTERCEPT:")
print(model.intercept_)

print("\nMODEL COEFFICIENT:")
print(model.coef_[0])


# ------------------------------------------------------------
# 6. MAKE PREDICTIONS
# ------------------------------------------------------------

y_pred = model.predict(X_test)

results = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred
})

print("\nACTUAL VS PREDICTED PRICES")
print(results.head(10))


# ------------------------------------------------------------
# 7. EVALUATE THE MODEL
# ------------------------------------------------------------

mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

r2 = r2_score(y_test, y_pred)

print("\nMODEL EVALUATION")

print("Mean Absolute Error:", mae)

print("Mean Squared Error:", mse)

print("Root Mean Squared Error:", rmse)

print("R-squared:", r2)


# ------------------------------------------------------------
# 8. VISUALIZE THE REGRESSION LINE
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

plt.scatter(
    X_test["horsepower"],
    y_test,
    label="Actual Prices"
)

# Sort horsepower values so the regression line is displayed
# in increasing order along the horizontal axis.

sorted_indices = np.argsort(X_test["horsepower"].values)

sorted_x = X_test["horsepower"].values[sorted_indices]

sorted_predictions = y_pred[sorted_indices]

plt.plot(
    sorted_x,
    sorted_predictions,
    label="Regression Line"
)

plt.title("Simple Linear Regression: Horsepower vs Price")

plt.xlabel("Horsepower")

plt.ylabel("Automobile Price")

plt.legend()

plt.tight_layout()

plt.savefig("01_simple_linear_regression.png")

plt.show()


print("\nSIMPLE LINEAR REGRESSION COMPLETED!")
