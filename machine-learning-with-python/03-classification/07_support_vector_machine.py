"""
Module 3: Classification
File 7: Support Vector Machine (SVM)

Goal:
Build an SVM classifier to predict Iris flower species.
"""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


# --------------------------------------------------
# 1. Load the Iris dataset
# --------------------------------------------------

iris = load_iris()

X = iris.data
y = iris.target

print("Number of samples:", len(X))
print("Flower species:", iris.target_names)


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

# SVM is sensitive to feature scales.
# StandardScaler standardizes the input features.

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

X_test_scaled = scaler.transform(X_test)


# --------------------------------------------------
# 4. Create the SVM model
# --------------------------------------------------

# kernel="linear" uses a linear decision boundary.
# C controls the penalty for classification errors.
#
# A higher C places more emphasis on classifying
# training observations correctly.

model = SVC(
    kernel="linear",
    C=1.0
)


# --------------------------------------------------
# 5. Train the model
# --------------------------------------------------

model.fit(X_train_scaled, y_train)


# --------------------------------------------------
# 6. Make predictions
# --------------------------------------------------

y_pred = model.predict(X_test_scaled)

print("\nActual Labels:")
print(y_test)

print("\nPredicted Labels:")
print(y_pred)


# --------------------------------------------------
# 7. Evaluate the model
# --------------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nSVM Accuracy:", accuracy)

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

new_flower = [[5.1, 3.5, 1.4, 0.2]]

new_flower_scaled = scaler.transform(new_flower)

prediction = model.predict(new_flower_scaled)

print("\nPredicted Flower Species:")
print(iris.target_names[prediction[0]])


# --------------------------------------------------
# 9. Display the number of support vectors
# --------------------------------------------------

print("\nSupport Vectors for Each Class:")
print(model.n_support_)

print("\nTotal Number of Support Vectors:")
print(model.n_support_.sum())