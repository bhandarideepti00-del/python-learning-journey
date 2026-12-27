# Module 5: Model Evaluation and Refinement
# File 3: Ridge Regression

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_squared_error, r2_score

# --------------------------------------------------
# 1. Create sample automobile dataset
# --------------------------------------------------

np.random.seed(42)

number_of_cars = 120

horsepower = np.random.randint(60, 250, number_of_cars)
engine_size = np.random.uniform(1.0, 4.5, number_of_cars)
curb_weight = np.random.randint(1800, 4000, number_of_cars)
highway_mpg = np.random.randint(15, 45, number_of_cars)

price = (
    4000
    + horsepower * 150
    + engine_size * 1800
    + curb_weight * 1.5
    - highway_mpg * 100
    + np.random.normal(0, 3000, number_of_cars)
)

data = pd.DataFrame({
    "horsepower": horsepower,
    "engine_size": engine_size,
    "curb_weight": curb_weight,
    "highway_mpg": highway_mpg,
    "price": price
})

X = data.drop("price", axis=1)
y = data["price"]

# --------------------------------------------------
# 2. Split the dataset
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --------------------------------------------------
# 3. Train ordinary Linear Regression
# --------------------------------------------------

linear_model = Pipeline([
    ("scaler", StandardScaler()),
    ("regression", LinearRegression())
])

linear_model.fit(X_train, y_train)

linear_predictions = linear_model.predict(X_test)

linear_mse = mean_squared_error(y_test, linear_predictions)
linear_rmse = np.sqrt(linear_mse)
linear_r2 = r2_score(y_test, linear_predictions)

# --------------------------------------------------
# 4. Train Ridge Regression with different alpha values
# --------------------------------------------------

alpha_values = [0.01, 0.1, 1, 10, 100, 1000]

results = []

for alpha in alpha_values:

    ridge_model = Pipeline([
        ("scaler", StandardScaler()),
        ("regression", Ridge(alpha=alpha))
    ])

    ridge_model.fit(X_train, y_train)

    predictions = ridge_model.predict(X_test)

    mse = mean_squared_error(y_test, predictions)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, predictions)

    results.append({
        "Alpha": alpha,
        "MSE": mse,
        "RMSE": rmse,
        "R2": r2
    })

# --------------------------------------------------
# 5. Display results
# --------------------------------------------------

results_df = pd.DataFrame(results)

print("\nLINEAR REGRESSION PERFORMANCE")
print(f"MSE:  {linear_mse:.2f}")
print(f"RMSE: {linear_rmse:.2f}")
print(f"R2:   {linear_r2:.4f}")

print("\nRIDGE REGRESSION PERFORMANCE")
print(results_df.to_string(index=False))

# --------------------------------------------------
# 6. Visualize the effect of alpha
# --------------------------------------------------

plt.figure(figsize=(9, 6))

plt.plot(
    results_df["Alpha"],
    results_df["RMSE"],
    marker="o",
    label="Ridge Regression RMSE"
)

plt.xscale("log")
plt.xlabel("Alpha (Regularization Strength)")
plt.ylabel("Testing RMSE")
plt.title("Effect of Alpha on Ridge Regression")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("03_ridge_alpha_comparison.png")
plt.show()

# --------------------------------------------------
# 7. Select the best alpha from this comparison
# --------------------------------------------------

best_row = results_df.loc[results_df["RMSE"].idxmin()]

print("\nBest alpha in this comparison:", best_row["Alpha"])
print("Lowest test RMSE:", round(best_row["RMSE"], 2))