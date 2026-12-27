# Module 5: Model Evaluation and Refinement
# File 1: Understanding Overfitting and Underfitting

import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_squared_error

# --------------------------------------------------
# 1. Create a sample automobile dataset
# --------------------------------------------------

np.random.seed(42)

# Horsepower values
horsepower = np.linspace(50, 250, 100)

# Generate a nonlinear relationship between horsepower and price
price = (
    4000
    + 80 * horsepower
    + 0.9 * horsepower ** 2
    + np.random.normal(0, 5000, 100)
)

X = horsepower.reshape(-1, 1)
y = price

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --------------------------------------------------
# 2. Create models with different complexity
# --------------------------------------------------

# Degree 1: Simple linear model (may underfit)
underfit_model = Pipeline([
    ("polynomial", PolynomialFeatures(degree=1)),
    ("regression", LinearRegression())
])

# Degree 2: Model that can capture the quadratic relationship
good_fit_model = Pipeline([
    ("polynomial", PolynomialFeatures(degree=2)),
    ("regression", LinearRegression())
])

# Degree 15: Highly complex model (may overfit)
overfit_model = Pipeline([
    ("polynomial", PolynomialFeatures(degree=15)),
    ("regression", LinearRegression())
])

models = {
    "Underfitting (Degree 1)": underfit_model,
    "Good Fit (Degree 2)": good_fit_model,
    "Overfitting (Degree 15)": overfit_model
}

# --------------------------------------------------
# 3. Train and evaluate each model
# --------------------------------------------------

print("MODEL PERFORMANCE COMPARISON")
print("-" * 60)

results = {}

for name, model in models.items():

    # Train the model
    model.fit(X_train, y_train)

    # Predictions
    train_predictions = model.predict(X_train)
    test_predictions = model.predict(X_test)

    # Calculate errors
    train_mse = mean_squared_error(y_train, train_predictions)
    test_mse = mean_squared_error(y_test, test_predictions)

    results[name] = (train_mse, test_mse)

    print(f"\n{name}")
    print(f"Training MSE: {train_mse:.2f}")
    print(f"Testing MSE:  {test_mse:.2f}")

# --------------------------------------------------
# 4. Visualize the fitted models
# --------------------------------------------------

X_plot = np.linspace(50, 250, 300).reshape(-1, 1)

plt.figure(figsize=(12, 7))

plt.scatter(
    X_train, y_train,
    color="blue", alpha=0.5,
    label="Training data"
)

plt.scatter(
    X_test, y_test,
    color="green", alpha=0.7,
    label="Testing data"
)

for name, model in models.items():

    predictions = model.predict(X_plot)

    plt.plot(
        X_plot,
        predictions,
        label=name
    )

plt.xlabel("Horsepower")
plt.ylabel("Automobile Price")
plt.title("Underfitting vs Good Fit vs Overfitting")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("01_overfitting_underfitting.png")
plt.show()

# --------------------------------------------------
# 5. Compare training and testing errors
# --------------------------------------------------

names = list(results.keys())

train_errors = [results[name][0] for name in names]
test_errors = [results[name][1] for name in names]

x = np.arange(len(names))
width = 0.35

plt.figure(figsize=(10, 6))

plt.bar(x - width / 2, train_errors, width, label="Training MSE")
plt.bar(x + width / 2, test_errors, width, label="Testing MSE")

plt.xticks(x, names, rotation=15)
plt.ylabel("Mean Squared Error")
plt.title("Training vs Testing Error")
plt.legend()
plt.tight_layout()

plt.savefig("01_training_testing_error.png")
plt.show()