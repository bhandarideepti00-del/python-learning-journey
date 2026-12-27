# Module 5: Model Evaluation and Refinement
# File 4: Hyperparameter Tuning Using Grid Search

import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# --------------------------------------------------
# 1. Create sample automobile dataset
# --------------------------------------------------

np.random.seed(42)

horsepower = np.linspace(50, 250, 150)

price = (
    4000
    + 80 * horsepower
    + 0.9 * horsepower ** 2
    + np.random.normal(0, 5000, 150)
)

X = horsepower.reshape(-1, 1)
y = price

# --------------------------------------------------
# 2. Split into training and testing data
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --------------------------------------------------
# 3. Build a machine learning pipeline
# --------------------------------------------------

pipeline = Pipeline([
    ("polynomial", PolynomialFeatures()),
    ("scaler", StandardScaler()),
    ("ridge", Ridge())
])

# --------------------------------------------------
# 4. Define the hyperparameter grid
# --------------------------------------------------

param_grid = {
    "polynomial__degree": [1, 2, 3, 4],
    "ridge__alpha": [0.01, 0.1, 1, 10, 100]
}

# --------------------------------------------------
# 5. Perform Grid Search with Cross-Validation
# --------------------------------------------------

grid_search = GridSearchCV(
    estimator=pipeline,
    param_grid=param_grid,
    cv=5,
    scoring="neg_mean_squared_error",
    n_jobs=-1,
    verbose=1
)

# Fit Grid Search using training data only
grid_search.fit(X_train, y_train)

# --------------------------------------------------
# 6. Display the best parameters
# --------------------------------------------------

print("\nBEST HYPERPARAMETERS")
print(grid_search.best_params_)

print("\nBEST CROSS-VALIDATION RMSE")
best_cv_rmse = np.sqrt(-grid_search.best_score_)
print(round(best_cv_rmse, 2))

# --------------------------------------------------
# 7. Evaluate the best model on test data
# --------------------------------------------------

best_model = grid_search.best_estimator_

test_predictions = best_model.predict(X_test)

mae = mean_absolute_error(y_test, test_predictions)
mse = mean_squared_error(y_test, test_predictions)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, test_predictions)

print("\nFINAL TEST PERFORMANCE")
print(f"MAE:  {mae:.2f}")
print(f"MSE:  {mse:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"R2:   {r2:.4f}")

# --------------------------------------------------
# 8. Display all grid search combinations
# --------------------------------------------------

results_df = pd.DataFrame(grid_search.cv_results_)

selected_results = results_df[
    [
        "param_polynomial__degree",
        "param_ridge__alpha",
        "mean_test_score",
        "rank_test_score"
    ]
].copy()

# Convert negative MSE into positive RMSE
selected_results["CV_RMSE"] = np.sqrt(
    -selected_results["mean_test_score"]
)

selected_results = selected_results.sort_values("rank_test_score")

print("\nGRID SEARCH COMPARISON")
print(
    selected_results[
        [
            "param_polynomial__degree",
            "param_ridge__alpha",
            "CV_RMSE",
            "rank_test_score"
        ]
    ].to_string(index=False)
)