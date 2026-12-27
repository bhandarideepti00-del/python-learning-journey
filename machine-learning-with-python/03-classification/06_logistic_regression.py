"""
Module 3: Classification
File 6: Logistic Regression

Goal:
Implement logistic regression for binary
classification using the Iris dataset.
"""

import numpy as np

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


# --------------------------------------------------
# 1. Load the Iris dataset
# --------------------------------------------------

iris = load_iris()

X = iris.data
y = iris.target

# Convert the problem into binary classification:
# 0 = Setosa
# 1 = Not Setosa (Versicolor or Virginica)

y_binary = (y != 0).astype(int)


# --------------------------------------------------
# 2. Split the dataset
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_binary,
    test_size=0.2,
    random_state=42,
    stratify=y_binary
)


# --------------------------------------------------
# 3. Scale the features
# --------------------------------------------------

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

X_test_scaled = scaler.transform(X_test)


# --------------------------------------------------
# 4. Create the Logistic Regression model
# --------------------------------------------------

model = LogisticRegression(max_iter=1000)


# --------------------------------------------------
# 5. Train the model
# --------------------------------------------------

model.fit(X_train_scaled, y_train)


# --------------------------------------------------
# 6. Make predictions
# --------------------------------------------------

y_pred = model.predict(X_test_scaled)


# --------------------------------------------------
# 7. Evaluate the model
# --------------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("Logistic Regression Accuracy:", accuracy)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        target_names=["Setosa", "Not Setosa"]
    )
)


# --------------------------------------------------
# 8. Predict probabilities
# --------------------------------------------------

# predict_proba() returns the estimated probability
# of belonging to each class.

probabilities = model.predict_proba(X_test_scaled)

print("\nFirst five probability predictions:")
print(probabilities[:5])


# --------------------------------------------------
# 9. Predict a new flower
# --------------------------------------------------

new_flower = [[5.1, 3.5, 1.4, 0.2]]

new_flower_scaled = scaler.transform(new_flower)

prediction = model.predict(new_flower_scaled)

probability = model.predict_proba(new_flower_scaled)

if prediction[0] == 0:
    print("\nPredicted Class: Setosa")
else:
    print("\nPredicted Class: Not Setosa")

print(
    "Probability of Not Setosa:",
    probability[0][1]
)


# --------------------------------------------------
# 10. Understand the classification threshold
# --------------------------------------------------

# Logistic regression estimates probabilities.
# A common default threshold is 0.5.
#
# Probability >= 0.5 --> Class 1
# Probability < 0.5  --> Class 0

print("\nDefault classification threshold: 0.5")