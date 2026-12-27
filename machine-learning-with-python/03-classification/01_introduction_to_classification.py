"""
Module 3: Classification
File 1: Introduction to Classification

Goal:
Understand how classification works using a simple
student pass/fail prediction example.
"""

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report


# --------------------------------------------------
# 1. Create a sample dataset
# --------------------------------------------------

# Study hours and attendance are the input features.
# Result is the target label:
# 1 = Pass
# 0 = Fail

data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8, 2, 3, 6, 7],
    "Attendance": [40, 50, 55, 60, 65, 70, 75, 90, 45, 55, 80, 85],
    "Result": [0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 1, 1]
}

df = pd.DataFrame(data)

print("Student Dataset:")
print(df)


# --------------------------------------------------
# 2. Separate features and target
# --------------------------------------------------

# X contains the input features.
# y contains the output labels.

X = df[["Study_Hours", "Attendance"]]
y = df["Result"]


# --------------------------------------------------
# 3. Split the dataset
# --------------------------------------------------

# Training data teaches the model.
# Testing data checks how well it predicts unseen examples.

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)


# --------------------------------------------------
# 4. Create and train a classification model
# --------------------------------------------------

model = DecisionTreeClassifier(random_state=42)

model.fit(X_train, y_train)


# --------------------------------------------------
# 5. Make predictions
# --------------------------------------------------

y_pred = model.predict(X_test)

print("\nActual Results:")
print(y_test.to_list())

print("\nPredicted Results:")
print(y_pred)


# --------------------------------------------------
# 6. Evaluate the model
# --------------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy)
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))


# --------------------------------------------------
# 7. Predict the result of a new student
# --------------------------------------------------

new_student = pd.DataFrame({
    "Study_Hours": [5],
    "Attendance": [75]
})

prediction = model.predict(new_student)

if prediction[0] == 1:
    print("\nPredicted result for the new student: PASS")
else:
    print("\nPredicted result for the new student: FAIL")