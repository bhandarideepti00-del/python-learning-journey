
# Module 2: Regression

## Overview

This module introduces Regression, a supervised machine learning technique used to predict continuous numerical values.

Regression helps us understand the relationship between independent variables (features) and a dependent variable (target).

This module focuses on:

1. Introduction to Regression
2. Simple Linear Regression
3. Multiple Linear Regression

The practical examples use Python and Scikit-learn to build, train, evaluate and interpret regression models.

## Learning Objectives

By the end of this module, you should be able to:

- Define regression and explain its purpose in machine learning.
- Understand independent and dependent variables.
- Differentiate regression from classification.
- Explain the concept of linear regression.
- Understand the slope and intercept of a regression line.
- Explain how the least squares method is used to fit a regression model.
- Implement simple linear regression using Scikit-learn.
- Implement multiple linear regression using Scikit-learn.
- Understand training and testing datasets.
- Evaluate regression models using MAE, MSE and R-squared.

---

## 1. Introduction to Regression

### What is Regression?

Regression is a supervised machine learning technique used to predict a continuous numerical value based on one or more input variables.

A regression model learns the relationship between input features and a numerical target from labelled training data.

For example:
- Predicting house prices based on house size.
- Estimating salary based on years of experience.
- Predicting exam scores based on study hours.
- Forecasting product sales based on advertising expenditure.
- Estimating electricity consumption based on temperature.

### Independent and Dependent Variables

**Independent Variable (X)**

The input variable used to predict the target.

It is also called a feature, predictor or explanatory variable.

**Dependent Variable (Y)**

The numerical output that the model attempts to predict.

It is also called the target, response or outcome variable.

Example:

Suppose we want to predict a student's examination score using the number of hours studied.

- Independent variable (X): Study hours
- Dependent variable (Y): Examination score

### Regression vs. Classification

| Regression | Classification |
|---|---|
| Predicts continuous numerical values. | Predicts categories or classes. |
| Output is a number. | Output is a class label. |
| Example: Predicting house prices. | Example: Predicting spam or not spam. |
| Example: Predicting temperature. | Example: Predicting whether a transaction is fraudulent. |

---

## 2. Simple Linear Regression

### What is Simple Linear Regression?

Simple Linear Regression is a regression technique that models the linear relationship between one independent variable and one dependent variable.

It fits a straight line through the observed data points to estimate the relationship between the two variables.

### Mathematical Equation

The equation of simple linear regression is:

Y = b0 + b1X + e

Where:

- Y = Dependent variable.
- X = Independent variable.
- b0 = Intercept.
- b1 = Slope or regression coefficient.
- e = Error term.

For prediction, the model estimates:

ŷ = b0 + b1X

Here, ŷ represents the predicted value.

### Understanding Slope and Intercept

**Slope (b1)**

The slope represents the expected change in the predicted dependent variable when the independent variable increases by one unit.

**Intercept (b0)**

The intercept represents the predicted value of Y when X is zero.

### Example

Suppose we want to predict examination scores based on the number of hours students study.

| Study Hours | Exam Score |
|---:|---:|
| 1 | 35 |
| 2 | 40 |
| 3 | 50 |
| 4 | 55 |
| 5 | 65 |
| 6 | 70 |

A simple linear regression model learns the relationship between study hours and examination scores.

It can then predict the score of a student who studies for a new number of hours.

### Least Squares Method

The least squares method estimates the regression coefficients by minimizing the sum of squared residuals.

A residual is the difference between an observed value and its predicted value.

Residual = Actual Value - Predicted Value

The model attempts to minimize the total squared prediction errors.

---

## 3. Multiple Linear Regression

### What is Multiple Linear Regression?

Multiple Linear Regression is a regression technique that models the relationship between one dependent variable and two or more independent variables.

Unlike simple linear regression, which uses only one predictor, multiple linear regression uses several predictors to estimate the target value.

### Mathematical Equation

The general equation is:

Y = b0 + b1X1 + b2X2 + ... + bnXn + e

Where:

- Y = Dependent variable.
- X1, X2, ..., Xn = Independent variables.
- b0 = Intercept.
- b1, b2, ..., bn = Regression coefficients.
- e = Error term.

### Example

Suppose we want to predict a student's examination score using:

- Study hours.
- Attendance percentage.
- Previous examination score.

The model learns how these features relate to the final examination score.

| Study Hours | Attendance (%) | Previous Score | Final Score |
|---:|---:|---:|---:|
| 2 | 60 | 40 | 45 |
| 3 | 70 | 50 | 55 |
| 4 | 75 | 55 | 62 |
| 5 | 80 | 60 | 70 |
| 6 | 85 | 65 | 78 |
| 7 | 90 | 75 | 88 |

The model uses all three independent variables to estimate the final score.

### Interpreting Regression Coefficients

Each coefficient represents the expected change in the predicted target for a one-unit increase in that feature, while keeping the other features constant.

For example, the study-hours coefficient estimates the change in predicted examination score for one additional study hour, holding attendance and previous score constant.

---

## 4. Evaluating Regression Models

After training a regression model, we need to evaluate how accurately it predicts unseen data.

Three commonly used evaluation metrics are:

### A. Mean Absolute Error (MAE)

MAE calculates the average absolute difference between actual and predicted values.

A lower MAE indicates smaller average prediction errors.

### B. Mean Squared Error (MSE)

MSE calculates the average squared difference between actual and predicted values.

It penalizes larger prediction errors more heavily than MAE.

### C. R-squared (R²)

R-squared measures how much of the variation in the target variable is explained by the model, relative to a baseline that predicts the training target mean.

A value closer to 1 generally indicates a better fit on the evaluated dataset.

R-squared can be negative on test data when the model performs worse than that baseline.

---

## 5. Simple vs. Multiple Linear Regression

| Basis | Simple Linear Regression | Multiple Linear Regression |
|---|---|---|
| Independent variables | One | Two or more |
| Dependent variables | One | One |
| Model | Straight-line relationship | Linear combination of predictors |
| Complexity | Simpler | More complex |
| Example | Predicting salary using experience | Predicting salary using experience, education and skills |

---

## 6. Practical Implementations

This module contains three Python programs:

| File | Topic |
|---|---|
| `01_introduction_to_regression.py` | Understanding regression, variables and residuals. |
| `02_simple_linear_regression.py` | Predicting examination scores using study hours. |
| `03_multiple_linear_regression.py` | Predicting examination scores using multiple features. |

## 7. Python Libraries Used

| Library | Purpose |
|---|---|
| NumPy | Numerical calculations and arrays. |
| Pandas | Creating and handling datasets. |
| Matplotlib | Visualizing data and regression lines. |
| Scikit-learn | Building, training and evaluating regression models. |

## 8. Installation

Install the required libraries:

```bash
python -m pip install numpy pandas matplotlib scikit-learn
```

## 9. Running the Programs

Run each program from the module directory:

```bash
python 01_introduction_to_regression.py
python 02_simple_linear_regression.py
python 03_multiple_linear_regression.py
```

## 10. Key Takeaways

- Regression is a supervised machine learning technique.
- Regression predicts continuous numerical values.
- Independent variables are used to predict the dependent variable.
- Simple linear regression uses one independent variable.
- Multiple linear regression uses two or more independent variables.
- The least squares method minimizes squared residuals.
- MAE, MSE and R-squared help evaluate regression models.
- A model should be evaluated on data it has not seen during training.

