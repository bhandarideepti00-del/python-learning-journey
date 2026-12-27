"""
Module 3: Classification
File 2: K-Nearest Neighbours (KNN)

Goal:
Build a KNN classifier to predict the species
of an Iris flower.
"""

import pandas as pd

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


# --------------------------------------------------
# 1. Load the Iris dataset
# --------------------------------------------------

iris = load_iris()

X = iris.data
y = iris.target

# Display the dataset information.
df = pd.DataFrame(X, columns=iris.feature_names)
df["Species"] = iris.target_names[y]

print("First five rows of the dataset:")
print(df.head())

print("\nFlower species:")
print(iris.target_names)


# --------------------------------------------------
# 2. Split the dataset
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# --------------------------------------------------
# 3. Feature scaling
# --------------------------------------------------

# KNN uses distances to identify nearby observations.
# Scaling prevents features with larger numerical
# values from dominating the distance calculation.

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

# Use the training data's scaling parameters on test data.
X_test_scaled = scaler.transform(X_test)


# --------------------------------------------------
# 4. Create the KNN model
# --------------------------------------------------

# n_neighbors=5 means the model checks five neighbours.

knn = KNeighborsClassifier(n_neighbors=5)


# --------------------------------------------------
# 5. Train the model
# --------------------------------------------------

knn.fit(X_train_scaled, y_train)


# --------------------------------------------------
# 6. Make predictions
# --------------------------------------------------

y_pred = knn.predict(X_test_scaled)

print("\nActual labels:")
print(y_test)

print("\nPredicted labels:")
print(y_pred)


# --------------------------------------------------
# 7. Evaluate the model
# --------------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy:", accuracy)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        target_names=iris.target_names
    )
)


# --------------------------------------------------
# 8. Predict a new flower
# --------------------------------------------------

# Measurements: sepal length, sepal width,
# petal length, petal width (all in cm).

new_flower = [[5.1, 3.5, 1.4, 0.2]]

new_flower_scaled = scaler.transform(new_flower)

prediction = knn.predict(new_flower_scaled)

print("\nPredicted flower species:")
print(iris.target_names[prediction[0]])