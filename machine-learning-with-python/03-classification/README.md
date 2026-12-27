# Module 3: Classification

## Overview

Classification is a supervised machine learning technique used to predict the category or class of a given input.

Unlike regression, which predicts continuous numerical values, classification predicts discrete labels.

Examples:
- Email classification: Spam or Not Spam
- Student performance: Pass or Fail
- Image classification: Cat, Dog or Bird
- Customer classification: Likely to Buy or Unlikely to Buy

In this module, we explore different classification algorithms using Python and Scikit-learn.

## Topics Covered

### 1. Introduction to Classification
- What is classification?
- Classification as supervised learning
- Features and target labels
- Binary and multiclass classification
- Training and testing datasets
- Classification workflow

### 2. K-Nearest Neighbours (KNN)
- Introduction to KNN
- How the KNN algorithm works
- Distance calculation
- Choosing the value of K
- Training a KNN classifier
- Making predictions

### 3. Evaluation Metrics in Classification
- Accuracy
- Confusion matrix
- True Positive (TP)
- True Negative (TN)
- False Positive (FP)
- False Negative (FN)
- Precision
- Recall
- F1-score
- Classification report

### 4. Introduction to Decision Trees
- What is a decision tree?
- Nodes and branches
- Root node and leaf nodes
- Decision-making through conditions
- Entropy and information gain
- Gini impurity

### 5. Building Decision Trees
- Loading a dataset
- Preparing training and testing data
- Creating a decision tree classifier
- Training the model
- Making predictions
- Evaluating the model
- Visualizing a decision tree
- Understanding tree depth and overfitting

### 6. Introduction to Logistic Regression
- What is logistic regression?
- Difference between linear and logistic regression
- Sigmoid function
- Probability estimation
- Classification threshold
- Binary classification using Scikit-learn

### 7. Support Vector Machine (SVM)
- Introduction to SVM
- Hyperplanes
- Support vectors
- Margins
- Linear and non-linear classification
- Kernel functions
- Training an SVM classifier

## Libraries Used

- **NumPy:** Numerical operations.
- **Pandas:** Data manipulation and analysis.
- **Matplotlib:** Data visualization.
- **Scikit-learn:** Machine learning algorithms and evaluation metrics.

## Installation

Install the required libraries using:

```bash
python -m pip install numpy pandas matplotlib scikit-learn
```

## Running the Programs

Run each Python file separately from this directory:

```bash
python 01_introduction_to_classification.py
python 02_k_nearest_neighbours.py
python 03_evaluation_metrics.py
python 04_introduction_to_decision_trees.py
python 05_building_decision_trees.py
python 06_logistic_regression.py
python 07_support_vector_machine.py
```

## Learning Objectives

After completing this module, I should be able to:

1. Understand the fundamentals of classification.
2. Explain how K-Nearest Neighbours works.
3. Evaluate classification models using different metrics.
4. Understand the structure and working of decision trees.
5. Build and visualize a decision tree classifier.
6. Understand and implement logistic regression.
7. Explain and implement Support Vector Machines.
8. Compare different classification algorithms.

## Tools and Environment

- Programming Language: Python
- IDE: Visual Studio Code
- Machine Learning Library: Scikit-learn
- Version Control: Git and GitHub