
# ============================================================
# MODULE 4 - MODEL DEVELOPMENT
# FILE 3: MODEL EVALUATION, POLYNOMIAL REGRESSION
# AND PIPELINES
# ============================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# ------------------------------------------------------------
# 1. CREATE A DATASET WITH A NONLINEAR RELATIONSHIP
# ------------------------------------------------------------

np.random.seed(42)

horsepower = np.linspace(60, 220, 100)

# Create a nonlinear relationship between horsepower and price.

price = (
    5000
    + 100 * horsepower
    + 0.8 * horsepower ** 2
    + np.random.normal(0, 1800, 100)
)

df = pd.DataFrame({
    "horsepower": horsepower,
    "price": price
})

X = df[["horsepower"]]

y = df["price"]


# ------------------------------------------------------------
# 2. SPLIT DATA
# ------------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# ------------------------------------------------------------
# 3. TRAIN A SIMPLE LINEAR REGRESSION MODEL
# ------------------------------------------------------------

linear_model = LinearRegression()

linear_model.fit(X_train, y_train)

linear_predictions = linear_model.predict(X_test)


# ------------------------------------------------------------
# 4. POLYNOMIAL REGRESSION
# ------------------------------------------------------------

# Polynomial regression adds powers of the original feature.
#
# For degree 2:
# y = b0 + b1*x + b2*x^2
#
# PolynomialFeatures creates the additional feature.
# LinearRegression estimates the coefficients.

polynomial_model = Pipeline([
    ("polynomial_features", PolynomialFeatures(degree=2)),
    ("linear_regression", LinearRegression())
])

polynomial_model.fit(X_train, y_train)

polynomial_predictions = polynomial_model.predict(X_test)


# ------------------------------------------------------------
# 5. MODEL EVALUATION
# ------------------------------------------------------------

def evaluate_model(actual, predicted, model_name):

    mae = mean_absolute_error(actual, predicted)

    mse = mean_squared_error(actual, predicted)

    rmse = np.sqrt(mse)

    r2 = r2_score(actual, predicted)

    print("\n", model_name)

    print("MAE:", mae)

    print("MSE:", mse)

    print("RMSE:", rmse)

    print("R-squared:", r2)

    return {
        "Model": model_name,
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse,
        "R2": r2
    }


linear_results = evaluate_model(
    y_test,
    linear_predictions,
    "Simple Linear Regression"
)

polynomial_results = evaluate_model(
    y_test,
    polynomial_predictions,
    "Polynomial Regression (Degree 2)"
)

comparison = pd.DataFrame([
    linear_results,
    polynomial_results
])

print("\nMODEL PERFORMANCE COMPARISON")

print(comparison)


# ------------------------------------------------------------
# 6. IN-SAMPLE EVALUATION
# ------------------------------------------------------------

# In-sample evaluation measures performance on the same
# observations used to fit the model.
#
# It describes how well the model fits its training data.
# It does not necessarily describe performance on unseen data.

linear_train_predictions = linear_model.predict(X_train)

polynomial_train_predictions = polynomial_model.predict(X_train)

print("\nIN-SAMPLE EVALUATION")

evaluate_model(
    y_train,
    linear_train_predictions,
    "Linear Regression - Training Data"
)

evaluate_model(
    y_train,
    polynomial_train_predictions,
    "Polynomial Regression - Training Data"
)


# ------------------------------------------------------------
# 7. VISUALIZE ACTUAL VS PREDICTED VALUES
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

plt.scatter(
    y_test,
    polynomial_predictions,
    label="Predicted Values"
)

# Reference line: perfect predictions would fall on this line.

minimum = min(y_test.min(), polynomial_predictions.min())

maximum = max(y_test.max(), polynomial_predictions.max())

plt.plot(
    [minimum, maximum],
    [minimum, maximum],
    linestyle="--",
    label="Perfect Prediction"
)

plt.title("Actual vs Predicted Automobile Prices")

plt.xlabel("Actual Price")

plt.ylabel("Predicted Price")

plt.legend()

plt.tight_layout()

plt.savefig("03_actual_vs_predicted.png")

plt.show()


# ------------------------------------------------------------
# 8. RESIDUAL ANALYSIS
# ------------------------------------------------------------

# Residual = Actual Value - Predicted Value

residuals = y_test - polynomial_predictions

plt.figure(figsize=(8, 5))

plt.scatter(
    polynomial_predictions,
    residuals
)

plt.axhline(
    y=0,
    linestyle="--"
)

plt.title("Residual Plot - Polynomial Regression")

plt.xlabel("Predicted Price")

plt.ylabel("Residual")

plt.tight_layout()

plt.savefig("03_residual_plot.png")

plt.show()


# ------------------------------------------------------------
# 9. VISUALIZE LINEAR VS POLYNOMIAL REGRESSION
# ------------------------------------------------------------

# Sort observations for smooth lines.

sorted_indices = np.argsort(X_test["horsepower"].values)

sorted_x = X_test["horsepower"].values[sorted_indices]

sorted_linear = linear_predictions[sorted_indices]

sorted_polynomial = polynomial_predictions[sorted_indices]

plt.figure(figsize=(9, 5))

plt.scatter(
    X_test["horsepower"],
    y_test,
    label="Actual Data"
)

plt.plot(
    sorted_x,
    sorted_linear,
    label="Linear Regression"
)

plt.plot(
    sorted_x,
    sorted_polynomial,
    label="Polynomial Regression"
)

plt.title("Linear vs Polynomial Regression")

plt.xlabel("Horsepower")

plt.ylabel("Price")

plt.legend()

plt.tight_layout()

plt.savefig("03_linear_vs_polynomial.png")

plt.show()


print("\nMODEL EVALUATION AND POLYNOMIAL REGRESSION COMPLETED!")
