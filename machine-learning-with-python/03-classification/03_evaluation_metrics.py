"""
Module 3: Classification
File 3: Evaluation Metrics

Goal:
Understand and calculate common classification
evaluation metrics using a real dataset.
"""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)


# --------------------------------------------------
# 1. Load the dataset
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
# 3. Scale the features
# --------------------------------------------------

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)


# --------------------------------------------------
# 4. Train a KNN classifier
# --------------------------------------------------

model = KNeighborsClassifier(n_neighbors=5)

model.fit(X_train, y_train)


# --------------------------------------------------
# 5. Make predictions
# --------------------------------------------------

y_pred = model.predict(X_test)


# --------------------------------------------------
# 6. Calculate evaluation metrics
# --------------------------------------------------

# Accuracy: Overall proportion of correct predictions.

accuracy = accuracy_score(y_test, y_pred)

# Precision: Of the observations predicted as a class,
# how many actually belong to that class?

precision = precision_score(
    y_test,
    y_pred,
    average="macro",
    zero_division=0
)

# Recall: Of the actual observations in a class,
# how many did the model correctly identify?

recall = recall_score(
    y_test,
    y_pred,
    average="macro",
    zero_division=0
)

# F1-score: Harmonic mean of precision and recall.

f1 = f1_score(
    y_test,
    y_pred,
    average="macro",
    zero_division=0
)


# --------------------------------------------------
# 7. Display the results
# --------------------------------------------------

print("CLASSIFICATION EVALUATION RESULTS")

print("\nAccuracy:", accuracy)
print("Precision (macro):", precision)
print("Recall (macro):", recall)
print("F1-score (macro):", f1)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nDetailed Classification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        target_names=iris.target_names,
        zero_division=0
    )
)


# --------------------------------------------------
# 8. Understand binary classification metrics
# --------------------------------------------------

# Example confusion matrix values for a binary problem:
#
# True Positive  = 40
# True Negative  = 50
# False Positive = 5
# False Negative = 5
#
# Accuracy = (TP + TN) / (TP + TN + FP + FN)
#
# Precision = TP / (TP + FP)
#
# Recall = TP / (TP + FN)
#
# F1-score = 2 * (Precision * Recall) /
#            (Precision + Recall)

TP = 40
TN = 50
FP = 5
FN = 5

binary_accuracy = (TP + TN) / (TP + TN + FP + FN)
binary_precision = TP / (TP + FP)
binary_recall = TP / (TP + FN)

binary_f1 = (
    2 * binary_precision * binary_recall
    / (binary_precision + binary_recall)
)

print("\nManual Binary Metric Calculation:")
print("Accuracy:", binary_accuracy)
print("Precision:", binary_precision)
print("Recall:", binary_recall)
print("F1-score:", binary_f1)