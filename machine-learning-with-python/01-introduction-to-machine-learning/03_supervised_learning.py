
# Module 1: Introduction to Machine Learning
# File 3: Supervised Learning - Classification

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report


# 1. Load the labelled dataset.

iris = load_iris()

X = iris.data       # Input features
y = iris.target     # Target labels

print("Dataset Features:")
print(iris.feature_names)

print("\nFlower Categories:")
print(iris.target_names)

print("\nTotal Samples:", len(X))


# 2. Divide the data into training and testing sets.

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))


# 3. Create a K-Nearest Neighbors classifier.

model = KNeighborsClassifier(n_neighbors=3)


# 4. Train the model.

model.fit(X_train, y_train)


# 5. Make predictions.

predictions = model.predict(X_test)


# 6. Evaluate model performance.

accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:", accuracy)

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions,
        target_names=iris.target_names
    )
)


# 7. Predict a new flower.

new_flower = [[5.1, 3.5, 1.4, 0.2]]

prediction = model.predict(new_flower)

predicted_species = iris.target_names[prediction[0]]

print("\nNew Flower Measurements:", new_flower)
print("Predicted Flower Species:", predicted_species)
