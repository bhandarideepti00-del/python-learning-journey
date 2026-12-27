"""
Module 4: Clustering
File 2: Hierarchical Clustering

Goal:
Implement agglomerative hierarchical clustering
and visualize the dendrogram.
"""

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import silhouette_score

from scipy.cluster.hierarchy import dendrogram, linkage


# --------------------------------------------------
# 1. Create a sample customer dataset
# --------------------------------------------------

data = {
    "Annual_Income": [
        15, 18, 20, 22,
        40, 42, 45, 48,
        65, 68, 70, 73
    ],
    "Spending_Score": [
        80, 85, 78, 90,
        40, 45, 38, 50,
        75, 80, 72, 85
    ]
}

df = pd.DataFrame(data)

print("Customer Dataset:")
print(df)


# --------------------------------------------------
# 2. Select the features
# --------------------------------------------------

X = df[["Annual_Income", "Spending_Score"]]


# --------------------------------------------------
# 3. Scale the features
# --------------------------------------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)


# --------------------------------------------------
# 4. Perform hierarchical linkage
# --------------------------------------------------

# Linkage describes how clusters are progressively
# combined.
#
# Ward's method merges clusters to minimize the
# increase in within-cluster variance.

linked = linkage(
    X_scaled,
    method="ward"
)


# --------------------------------------------------
# 5. Visualize the dendrogram
# --------------------------------------------------

plt.figure(figsize=(12, 6))

dendrogram(
    linked,
    labels=[str(i) for i in range(len(df))],
    leaf_rotation=0
)

plt.title("Hierarchical Clustering Dendrogram")
plt.xlabel("Customer Index")
plt.ylabel("Distance")
plt.grid(axis="y")

plt.show()


# --------------------------------------------------
# 6. Build the Agglomerative Clustering model
# --------------------------------------------------

# n_clusters=3 means we want to divide the data
# into three final clusters.
#
# linkage="ward" uses Ward's variance-minimizing method.

model = AgglomerativeClustering(
    n_clusters=3,
    linkage="ward"
)


# --------------------------------------------------
# 7. Fit the model and assign cluster labels
# --------------------------------------------------

df["Cluster"] = model.fit_predict(X_scaled)

print("\nCustomer Clusters:")
print(df)


# --------------------------------------------------
# 8. Evaluate clustering
# --------------------------------------------------

score = silhouette_score(
    X_scaled,
    df["Cluster"]
)

print("\nSilhouette Score:", score)


# --------------------------------------------------
# 9. Visualize the clusters
# --------------------------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=df["Cluster"],
    cmap="viridis",
    s=100
)

plt.title("Agglomerative Hierarchical Clustering")
plt.xlabel("Scaled Annual Income")
plt.ylabel("Scaled Spending Score")
plt.grid(True)

plt.show()


# --------------------------------------------------
# 10. Display the main hierarchical clustering ideas
# --------------------------------------------------

print("\nHierarchical Clustering Concepts:")

print("Agglomerative: Starts with individual points "
      "and merges them into clusters.")

print("Divisive: Starts with one large cluster "
      "and repeatedly divides it.")

print("Dendrogram: A tree-like diagram showing "
      "how clusters are merged or divided.")

print("Ward Linkage: Merges clusters to minimize "
      "the increase in within-cluster variance.")

print("Single Linkage: Uses the minimum distance "
      "between points in two clusters.")

print("Complete Linkage: Uses the maximum distance "
      "between points in two clusters.")

print("Average Linkage: Uses the average distance "
      "between points in two clusters.")