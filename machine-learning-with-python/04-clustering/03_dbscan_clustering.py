"""
Module 4: Clustering
File 3: DBSCAN Clustering

Goal:
Implement DBSCAN to identify clusters of different
shapes and detect noise points.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import make_moons
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import DBSCAN
from sklearn.metrics import silhouette_score


# --------------------------------------------------
# 1. Generate a sample dataset
# --------------------------------------------------

# make_moons creates two crescent-shaped groups.
# This dataset helps demonstrate why density-based
# clustering can work well with non-circular clusters.

X, original_labels = make_moons(
    n_samples=300,
    noise=0.08,
    random_state=42
)

df = pd.DataFrame(
    X,
    columns=["Feature_1", "Feature_2"]
)

print("First five data points:")
print(df.head())


# --------------------------------------------------
# 2. Scale the features
# --------------------------------------------------

# DBSCAN uses distances to identify dense regions.
# Scaling is important when features have different
# numerical ranges.

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)


# --------------------------------------------------
# 3. Create the DBSCAN model
# --------------------------------------------------

# eps:
# Maximum distance between two samples for them
# to be considered neighbours.
#
# min_samples:
# Minimum number of nearby samples needed for
# a point to be considered a core point.

dbscan = DBSCAN(
    eps=0.25,
    min_samples=5
)


# --------------------------------------------------
# 4. Fit the model and predict clusters
# --------------------------------------------------

labels = dbscan.fit_predict(X_scaled)

df["Cluster"] = labels

print("\nDBSCAN Cluster Assignments:")
print(df.head(15))


# --------------------------------------------------
# 5. Identify the number of clusters and noise points
# --------------------------------------------------

# DBSCAN uses -1 to identify noise points.

unique_labels = set(labels)

number_of_clusters = len(unique_labels - {-1})

number_of_noise_points = np.sum(labels == -1)

print("\nNumber of Clusters:", number_of_clusters)

print("Number of Noise Points:", number_of_noise_points)


# --------------------------------------------------
# 6. Understand DBSCAN point types
# --------------------------------------------------

# Core Point:
# A point having at least min_samples observations
# in its eps neighbourhood, including itself.
#
# Border Point:
# A non-core point that lies within the eps
# neighbourhood of a core point.
#
# Noise Point:
# A point that is neither a core point nor
# density-reachable from a core point.

core_indices = dbscan.core_sample_indices_

print("\nNumber of Core Points:", len(core_indices))


# --------------------------------------------------
# 7. Evaluate the clustering result
# --------------------------------------------------

# Silhouette score is calculated only on non-noise
# observations here. We check that at least two
# clusters remain and that the score is valid.

non_noise_mask = labels != -1

non_noise_labels = labels[non_noise_mask]

if (
    len(set(non_noise_labels)) >= 2
    and len(non_noise_labels) > len(set(non_noise_labels))
):

    score = silhouette_score(
        X_scaled[non_noise_mask],
        non_noise_labels
    )

    print("\nSilhouette Score (excluding noise):", score)

else:

    print(
        "\nSilhouette score cannot be calculated "
        "because fewer than two valid clusters remain."
    )


# --------------------------------------------------
# 8. Visualize DBSCAN clusters
# --------------------------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=labels,
    cmap="viridis",
    s=50
)

plt.title("DBSCAN Clustering")
plt.xlabel("Scaled Feature 1")
plt.ylabel("Scaled Feature 2")
plt.grid(True)

plt.show()


# --------------------------------------------------
# 9. Compare DBSCAN parameters
# --------------------------------------------------

# Different eps and min_samples values can produce
# different numbers of clusters and noise points.

parameter_values = [
    (0.15, 5),
    (0.25, 5),
    (0.35, 5)
]

print("\nDBSCAN Parameter Comparison:")

for eps_value, min_samples_value in parameter_values:

    test_model = DBSCAN(
        eps=eps_value,
        min_samples=min_samples_value
    )

    test_labels = test_model.fit_predict(X_scaled)

    cluster_count = len(set(test_labels) - {-1})

    noise_count = np.sum(test_labels == -1)

    print(
        f"eps={eps_value}, "
        f"min_samples={min_samples_value}, "
        f"clusters={cluster_count}, "
        f"noise_points={noise_count}"
    )