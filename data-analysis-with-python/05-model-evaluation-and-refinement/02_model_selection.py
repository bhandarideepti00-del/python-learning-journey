# Module 5: Model Evaluation and Refinement
# File 2: Model Selection Using Cross-Validation

import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_squared_error, r2_score

# --------------------------------------------------
# 1. Create sample automobile data
# --------------------------------------------------

np.random.seed(42)

horsepower = np.linspace(50, 250, 120)

price = (
    4000
    + 80 * horsepower
    + 0.9 * horsepower ** 2
    + np.random.normal(0, 5000, 120)
)

X = horsepower.reshape(-1, 1)
y = price

# Keep test data separate for final evaluation
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --------------------------------------------------
# 2. Compare polynomial regression models
# --------------------------------------------------

degrees = [1, 2, 3, 5, 8, 12]

results = []

for degree in degrees:

    model = Pipeline([
        ("polynomial", PolynomialFeatures(degree=degree)),
        ("scaler", StandardScaler()),
        ("regression", LinearRegression())
    ])

    # Evaluate using cross-validation on training data
    cv_scores = cross_val_score(
        model,
        X_train,
        y_train,
        cv=5,
        scoring="neg_mean_squared_error"
    )

    # Convert negative MSE scores into positive RMSE
    cv_rmse = np.sqrt(-cv_scores.mean())

    results.append({
        "Polynomial Degree": degree,
        "Cross-Validation RMSE": cv_rmse
    })

# --------------------------------------------------
# 3. Display model comparison
# --------------------------------------------------

results_df = pd.DataFrame(results)

print("\nMODEL SELECTION RESULTS")
print(results_df.to_string(index=False))

# Select degree with the lowest cross-validation RMSE
best_degree = results_df.loc[
    results_df["Cross-Validation RMSE"].idxmin(),
    "Polynomial Degree"
]

print("\nBest polynomial degree:", best_degree)

# --------------------------------------------------
# 4. Train the selected model
# --------------------------------------------------

best_model = Pipeline([
    ("polynomial", PolynomialFeatures(degree=int(best_degree))),
    ("scaler", StandardScaler()),
    ("regression", LinearRegression())
])

best_model.fit(X_train, y_train)

# --------------------------------------------------
# 5. Evaluate on unseen test data
# --------------------------------------------------

test_predictions = best_model.predict(X_test)

test_mse = mean_squared_error(y_test, test_predictions)
test_rmse = np.sqrt(test_mse)
test_r2 = r2_score(y_test, test_predictions)

print("\nFINAL TEST PERFORMANCE")
print(f"Test MSE:  {test_mse:.2f}")
print(f"Test RMSE: {test_rmse:.2f}")
print(f"Test R2:   {test_r2:.4f}")

# --------------------------------------------------
# 6. Important model selection reminder
# --------------------------------------------------

print("\nModel selection is based on cross-validation.")
print("The test set is kept separate for final evaluation.")