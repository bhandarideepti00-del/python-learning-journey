
# ============================================================
# Module 2: Regression
# File 2: Simple Linear Regression
# ============================================================

# Import Pandas for creating and handling the dataset.
import pandas as pd

# Import Matplotlib for visualization.
import matplotlib.pyplot as plt

# Import train_test_split to divide the dataset.
from sklearn.model_selection import train_test_split

# Import LinearRegression to create our regression model.
from sklearn.linear_model import LinearRegression

# Import evaluation metrics.
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score


# ------------------------------------------------------------
# 1. Create the dataset
# ------------------------------------------------------------

# We will predict examination scores using study hours.
# Each row represents one student's observations.

data = {
    "Study_Hours": [
        1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
        2, 3, 5, 6, 8, 9, 4, 7, 10, 1
    ],

    "Exam_Score": [
        35, 40, 50, 55, 65, 70, 75, 85, 90, 95,
        42, 48, 63, 68, 82, 88, 58, 78, 98, 32
    ]
}

# Convert the dictionary into a DataFrame.
df = pd.DataFrame(data)

print("STUDENT DATASET")
print(df)


# ------------------------------------------------------------
# 2. Separate independent and dependent variables
# ------------------------------------------------------------

# X contains the independent variable.
# Double brackets keep X in a two-dimensional DataFrame format.

X = df[["Study_Hours"]]

# y contains the dependent variable that we want to predict.

y = df["Exam_Score"]


# ------------------------------------------------------------
# 3. Split the dataset into training and testing data
# ------------------------------------------------------------

# Training data is used to teach the model.
# Testing data is used to evaluate its performance on unseen data.

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))


# ------------------------------------------------------------
# 4. Create the Linear Regression model
# ------------------------------------------------------------

# LinearRegression creates a model that learns a linear
# relationship between the independent and dependent variables.

model = LinearRegression()


# ------------------------------------------------------------
# 5. Train the model
# ------------------------------------------------------------

# fit() finds the best-fitting slope and intercept
# using the training dataset.

model.fit(X_train, y_train)


# ------------------------------------------------------------
# 6. Display the regression equation
# ------------------------------------------------------------

# coef_ represents the slope.
# intercept_ represents the intercept.

slope = model.coef_[0]
intercept = model.intercept_

print("\nREGRESSION MODEL")

print("Slope:", slope)
print("Intercept:", intercept)

print(
    f"Regression Equation: Exam Score = "
    f"{intercept:.2f} + ({slope:.2f} * Study Hours)"
)


# ------------------------------------------------------------
# 7. Make predictions using the testing data
# ------------------------------------------------------------

# predict() uses the trained model to estimate examination scores.

y_pred = model.predict(X_test)

# Compare actual and predicted values.
comparison = pd.DataFrame({
    "Study_Hours": X_test["Study_Hours"],
    "Actual_Score": y_test,
    "Predicted_Score": y_pred
})

print("\nACTUAL VS PREDICTED SCORES")
print(comparison)


# ------------------------------------------------------------
# 8. Evaluate the model
# ------------------------------------------------------------

# MAE: Average absolute prediction error.
mae = mean_absolute_error(y_test, y_pred)

# MSE: Average squared prediction error.
mse = mean_squared_error(y_test, y_pred)

# R-squared: Proportion of target variation explained
# by the model relative to a mean-prediction baseline.
r2 = r2_score(y_test, y_pred)

print("\nMODEL EVALUATION")

print("Mean Absolute Error (MAE):", mae)
print("Mean Squared Error (MSE):", mse)
print("R-squared (R2):", r2)


# ------------------------------------------------------------
# 9. Predict the score of a new student
# ------------------------------------------------------------

# Suppose a new student studies for 7.5 hours.

new_student = pd.DataFrame({
    "Study_Hours": [7.5]
})

predicted_score = model.predict(new_student)

print("\nNEW STUDENT PREDICTION")
print("Study Hours:", 7.5)
print("Predicted Exam Score:", predicted_score[0])


# ------------------------------------------------------------
# 10. Visualize the regression line
# ------------------------------------------------------------

# Plot the original observations as scatter points.
plt.scatter(
    X["Study_Hours"],
    y,
    color="blue",
    label="Actual Data"
)

# Plot the regression line using predictions from the model.
plt.plot(
    X["Study_Hours"],
    model.predict(X),
    color="red",
    label="Regression Line"
)

# Add labels and title.
plt.xlabel("Study Hours")
plt.ylabel("Exam Score")
plt.title("Simple Linear Regression")

# Display the legend.
plt.legend()

# Display the graph.
plt.show()
