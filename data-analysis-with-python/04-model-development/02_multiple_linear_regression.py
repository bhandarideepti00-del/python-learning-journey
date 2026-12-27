
# ============================================================
# MODULE 4 - MODEL DEVELOPMENT
# FILE 2: MULTIPLE LINEAR REGRESSION
# ============================================================

import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# ------------------------------------------------------------
# 1. CREATE THE AUTOMOBILE DATASET
# ------------------------------------------------------------

np.random.seed(42)

number_of_cars = 100

horsepower = np.random.randint(60, 220, number_of_cars)

engine_size = np.random.uniform(1.0, 4.0, number_of_cars)

curb_weight = np.random.randint(1500, 3500, number_of_cars)

highway_mpg = np.random.randint(18, 45, number_of_cars)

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

print("AUTOMOBILE DATASET")
print(df.head())


# ------------------------------------------------------------
# 2. SELECT MULTIPLE INDEPENDENT VARIABLES
# ------------------------------------------------------------

# Independent variables (X):
# - horsepower
# - engine_size
# - curb_weight
# - highway_mpg
#
# Dependent variable (y):
# - price

X = df[
    [
        "horsepower",
        "engine_size",
        "curb_weight",
        "highway_mpg"
    ]
]

y = df["price"]


# ------------------------------------------------------------
# 3. SPLIT DATA INTO TRAINING AND TESTING SETS
# ------------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining data shape:", X_train.shape)

print("Testing data shape:", X_test.shape)


# ------------------------------------------------------------
# 4. BUILD AND TRAIN THE MODEL
# ------------------------------------------------------------

model = LinearRegression()

model.fit(X_train, y_train)


# ------------------------------------------------------------
# 5. EXAMINE MODEL COEFFICIENTS
# ------------------------------------------------------------

# Each coefficient represents the estimated change in
# predicted price for a one-unit increase in that feature,
# keeping the other features constant.

coefficients = pd.DataFrame({
    "Feature": X.columns,
    "Coefficient": model.coef_
})

print("\nMODEL INTERCEPT:")

print(model.intercept_)

print("\nMODEL COEFFICIENTS:")

print(coefficients)


# ------------------------------------------------------------
# 6. MAKE PREDICTIONS
# ------------------------------------------------------------

y_pred = model.predict(X_test)

results = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred
})

print("\nACTUAL VS PREDICTED VALUES")

print(results.head(10))


# ------------------------------------------------------------
# 7. EVALUATE THE MODEL
# ------------------------------------------------------------

mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

r2 = r2_score(y_test, y_pred)

print("\nMULTIPLE LINEAR REGRESSION EVALUATION")

print("MAE:", mae)

print("MSE:", mse)

print("RMSE:", rmse)

print("R-squared:", r2)


# ------------------------------------------------------------
# 8. COMPARE ACTUAL AND PREDICTED VALUES
# ------------------------------------------------------------

comparison = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred
})

print("\nPREDICTION COMPARISON")

print(comparison)


print("\nMULTIPLE LINEAR REGRESSION COMPLETED!")
