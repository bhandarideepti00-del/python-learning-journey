# Module 3 – Exploratory Data Analysis (EDA)

## Overview

Exploratory Data Analysis (EDA) is the process of examining and understanding a dataset before applying statistical models or machine learning algorithms.

EDA helps identify patterns, relationships, distributions, unusual observations, and important variables within a dataset.

This module explores automobile data to investigate the characteristics that may influence car prices.

## Learning Objectives

- Understand the purpose and importance of Exploratory Data Analysis.
- Perform descriptive statistical analysis using Pandas.
- Summarize categorical and numerical variables.
- Group and aggregate data using `groupby()`.
- Understand and perform Analysis of Variance (ANOVA).
- Identify relationships between numerical variables using correlation.
- Interpret Pearson correlation coefficients and p-values.

## Topics Covered

### 1. Exploratory Data Analysis
- Introduction to EDA.
- Understanding dataset characteristics.
- Identifying patterns and relationships.
- Univariate and bivariate analysis.
- Box plots and scatter plots.

### 2. Descriptive Statistics
- Mean, median, and mode.
- Minimum and maximum values.
- Range, variance, and standard deviation.
- Quartiles and interquartile range.
- `describe()` and `value_counts()`.

### 3. GroupBy in Python
- Grouping observations by categorical variables.
- Applying aggregation functions.
- Calculating group-wise mean, minimum, maximum, and count.
- Creating pivot tables using `pivot_table()`.

### 4. Analysis of Variance (ANOVA)
- Introduction to ANOVA.
- Comparing means across multiple groups.
- Null and alternative hypotheses.
- F-statistic and p-value.
- Performing one-way ANOVA using SciPy.

### 5. Correlation
- Understanding relationships between numerical variables.
- Positive, negative, and weak correlations.
- Pearson correlation coefficient.
- Correlation matrices.
- Correlation heatmaps.

### 6. Correlation – Statistics
- Pearson correlation test.
- Correlation coefficient (r).
- Statistical significance.
- Interpreting p-values.
- Understanding the difference between correlation and causation.

## Practical Implementation

A sample automobile dataset will be generated to investigate the relationship between car characteristics and price.

The practical exercise includes:

- Exploring the dataset.
- Calculating descriptive statistics.
- Grouping automobiles by drive-wheel type.
- Comparing average prices across groups.
- Performing one-way ANOVA.
- Calculating Pearson correlation coefficients.
- Testing the statistical significance of correlations.
- Generating box plots, scatter plots, and a correlation heatmap.

## Libraries Required

- NumPy
- Pandas
- Matplotlib
- Seaborn
- SciPy

## Installation

```bash
python -m pip install numpy pandas matplotlib seaborn scipy
```

## Output Files

The program generates:

- `automobile_eda_dataset.csv`
- `01_price_distribution.png`
- `02_price_by_drive_wheels.png`
- `03_horsepower_vs_price.png`
- `04_correlation_heatmap.png`

## Course Reference

Cognitive Class – Data Analysis with Python (DA0101EN).

https://apps.cognitiveclass.ai/learning/course/course-v1:CognitiveClass+DA0101EN+v2/home