# Module 4: Clustering

## Overview

Clustering is an unsupervised machine learning technique used to group similar data points together.

Unlike supervised learning, clustering does not require predefined target labels. Instead, algorithms identify patterns and similarities within the dataset.

Examples:
- Customer segmentation: Grouping customers based on purchasing behaviour.
- Document clustering: Grouping similar documents.
- Image segmentation: Grouping similar pixels.
- Anomaly detection: Identifying unusual data points.

## Topics Covered

### 1. K-Means Clustering
- Introduction to K-Means
- Understanding centroids
- Choosing the number of clusters (K)
- Assigning data points to clusters
- Updating centroids
- Iterative clustering process
- Elbow method
- Silhouette score
- Implementing K-Means using Scikit-learn

### 2. Hierarchical Clustering
- Introduction to hierarchical clustering
- Agglomerative clustering
- Divisive clustering
- Understanding clusters and distances
- Single linkage
- Complete linkage
- Average linkage
- Ward's method
- Dendrogram visualization
- Implementing hierarchical clustering

### 3. DBSCAN Clustering
- Introduction to DBSCAN
- Density-based clustering
- Core points
- Border points
- Noise points
- Epsilon (eps)
- Minimum samples (min_samples)
- Identifying clusters of arbitrary shapes
- Implementing DBSCAN using Scikit-learn

## Libraries Used

- **NumPy:** Numerical operations.
- **Pandas:** Data manipulation and analysis.
- **Matplotlib:** Data visualization.
- **Scikit-learn:** Clustering algorithms and evaluation metrics.
- **SciPy:** Hierarchical clustering and dendrogram visualization.

## Installation

Install the required libraries:

```bash
python -m pip install numpy pandas matplotlib scikit-learn scipy
```

## Running the Programs

Run each Python file separately:

```bash
python 01_k_means_clustering.py
python 02_hierarchical_clustering.py
python 03_dbscan_clustering.py
```

## Learning Objectives

After completing this module, I should be able to:

1. Explain the concept of unsupervised learning and clustering.
2. Understand how K-Means groups similar data points.
3. Determine a suitable number of clusters using the Elbow Method.
4. Understand hierarchical clustering and dendrograms.
5. Explain the difference between agglomerative and divisive clustering.
6. Understand how DBSCAN identifies clusters based on data density.
7. Distinguish between core points, border points and noise points.
8. Implement and visualize all three clustering algorithms.
9. Compare the strengths and limitations of different clustering methods.

## Tools and Environment

- Programming Language: Python
- IDE: Visual Studio Code
- Machine Learning Library: Scikit-learn
- Data Visualization: Matplotlib
- Scientific Computing: NumPy and SciPy
- Version Control: Git and GitHub