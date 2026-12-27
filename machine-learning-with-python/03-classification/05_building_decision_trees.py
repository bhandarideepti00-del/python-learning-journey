"""
Module 3: Classification
File 5: Building Decision Trees

Goal:
Build, train, evaluate and visualize
a Decision Tree classifier.
"""

import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


# --------------------------------------------------
# 1. Load the Iris dataset
# --------------------------------------------------

iris = load_iris()

X = iris.data
y = iris.target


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
# 3. Create the Decision Tree model
# --------------------------------------------------

# max_depth controls how deep the tree can grow.
# A limited depth can help reduce overfitting.
#
# criterion="gini" uses Gini impurity to evaluate splits.

model = DecisionTreeClassifier(
    criterion="gini",
    max_depth=3,
    random_state=42
)


# --------------------------------------------------
# 4. Train the model
# --------------------------------------------------

model.fit(X_train, y_train)


# --------------------------------------------------
# 5. Make predictions
# --------------------------------------------------

y_pred = model.predict(X_test)


# --------------------------------------------------
# 6. Evaluate the model
# --------------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("Decision Tree Accuracy:", accuracy)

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
# 7. Predict a new flower
# --------------------------------------------------

new_flower = [[5.1, 3.5, 1.4, 0.2]]

prediction = model.predict(new_flower)

print("\nPredicted Species:")
print(iris.target_names[prediction[0]])


# --------------------------------------------------
# 8. Visualize the decision tree
# --------------------------------------------------

plt.figure(figsize=(16, 9))

plot_tree(
    model,
    feature_names=iris.feature_names,
    class_names=iris.target_names,
    filled=True,
    rounded=True
)

plt.title("Decision Tree Classifier")

plt.tight_layout()

plt.show()