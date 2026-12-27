"""
Module 4: Clustering
File 1: K-Means Clustering

Goal:
Understand and implement K-Means clustering
using customer income and spending data.
"""

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score


# --------------------------------------------------
# 1. Create a sample customer dataset
# --------------------------------------------------

# Annual income is measured in thousands.
# Spending score ranges from 1 to 100.
#
# There are no target labels because K-Means
# is an unsupervised learning algorithm.

data = {
    "Annual_Income": [
        15, 18, 20, 22, 25,
        40, 42, 45, 48, 50,
        65, 68, 70, 73, 75,
        85, 88, 90, 95, 98
    ],
    "Spending_Score": [
        80, 85, 78, 90, 82,
        40, 45, 38, 50, 42,
        75, 80, 72, 85, 78,
        20, 25, 18, 30, 22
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

# Scaling helps ensure that both features contribute
# fairly to distance calculations.

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)


# --------------------------------------------------
# 4. Find a suitable number of clusters
#    using the Elbow Method
# --------------------------------------------------

# Inertia measures the sum of squared distances
# between data points and their assigned centroids.
#
# We calculate inertia for different values of K.

inertia_values = []

k_values = range(1, 8)

for k in k_values:

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(X_scaled)

    inertia_values.append(model.inertia_)


# Plot the Elbow Method graph.

plt.figure(figsize=(8, 5))

plt.plot(
    list(k_values),
    inertia_values,
    marker="o"
)

plt.title("Elbow Method")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")
plt.xticks(list(k_values))
plt.grid(True)

plt.show()


# --------------------------------------------------
# 5. Build the K-Means model
# --------------------------------------------------

# For this example, we choose K = 4.
# The Elbow Method helps us investigate a suitable K;
# it does not automatically guarantee the best value.

kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)


# --------------------------------------------------
# 6. Train the model and assign cluster labels
# --------------------------------------------------

df["Cluster"] = kmeans.fit_predict(X_scaled)

print("\nCustomer Clusters:")
print(df)


# --------------------------------------------------
# 7. Display the cluster centroids
# --------------------------------------------------

# Convert the scaled centroids back to the
# original feature units for easier interpretation.

centroids = scaler.inverse_transform(kmeans.cluster_centers_)

centroid_df = pd.DataFrame(
    centroids,
    columns=["Annual_Income", "Spending_Score"]
)

print("\nCluster Centroids:")
print(centroid_df)


# --------------------------------------------------
# 8. Evaluate clustering using silhouette score
# --------------------------------------------------

# Silhouette score ranges from -1 to 1.
# Higher values generally indicate better-separated
# and more compact clusters.

score = silhouette_score(X_scaled, df["Cluster"])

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
    s=80
)

# Mark the cluster centroids.

plt.scatter(
    kmeans.cluster_centers_[:, 0],
    kmeans.cluster_centers_[:, 1],
    color="red",
    marker="X",
    s=200,
    label="Centroids"
)

plt.title("Customer Segmentation using K-Means")
plt.xlabel("Scaled Annual Income")
plt.ylabel("Scaled Spending Score")
plt.legend()
plt.grid(True)

plt.show()