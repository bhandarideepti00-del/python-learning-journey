# Module 5: Model Evaluation and Refinement

## Learning objectives

This module explores how to evaluate machine learning models, identify problems such as overfitting and underfitting, and improve model performance through model selection and hyperparameter tuning.

## Topics covered

1. **Overfitting and Underfitting**
   - Understanding overfitting and underfitting.
   - Training error versus testing error.
   - Model complexity and generalization.
   - Identifying models that do not generalize well.

2. **Model Selection**
   - Comparing different regression models.
   - Polynomial regression with different degrees.
   - Cross-validation.
   - Selecting a model based on validation performance.

3. **Ridge Regression**
   - Introduction to regularization.
   - Understanding the Ridge regression penalty.
   - The effect of the alpha parameter.
   - Comparing Linear Regression and Ridge Regression.

4. **Grid Search**
   - Introduction to hyperparameter tuning.
   - Understanding GridSearchCV.
   - Searching for the best polynomial degree and Ridge alpha.
   - Evaluating the selected model on unseen test data.

## Python files

| File | Description |
|---|---|
| `01_overfitting_underfitting.py` | Demonstrates underfitting, a suitable fit, and overfitting using polynomial regression. |
| `02_model_selection.py` | Compares regression models using cross-validation. |
| `03_ridge_regression.py` | Implements Ridge regression and compares different alpha values. |
| `04_grid_search.py` | Uses GridSearchCV to find suitable model hyperparameters. |

## Libraries required

```bash
python -m pip install numpy pandas matplotlib scikit-learn
```

## Running the programs

Run each Python file separately:

```bash
python 01_overfitting_underfitting.py
python 02_model_selection.py
python 03_ridge_regression.py
python 04_grid_search.py
```

## Important evaluation concepts

- **Training error:** Error measured using the data used to train the model.
- **Testing error:** Error measured using unseen data.
- **Cross-validation:** Evaluates a model across multiple training and validation splits.
- **Regularization:** Adds a penalty to discourage unnecessarily large model coefficients.
- **Hyperparameter tuning:** Searches for parameter settings that improve model performance.
- **Generalization:** The ability of a model to perform well on unseen data.

## Note

The programs use generated automobile datasets for educational purposes. Their results demonstrate machine learning concepts and should not be interpreted as real automobile market predictions.