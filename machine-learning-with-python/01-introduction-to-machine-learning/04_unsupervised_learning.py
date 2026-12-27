
# Module 1: Introduction to Machine Learning
# File 4: Unsupervised Learning - Clustering

import numpy as np

from sklearn.cluster import KMeans


# 1. Create sample customer data.
# Each customer has:
# - Annual spending (in thousands)
# - Number of purchases

customers = np.array([
    [10, 2],
    [12, 3],
    [15, 4],
    [80, 15],
    [85, 17],
    [90, 18],
    [40, 8],
    [45, 9],
    [50, 10]
])

print("Customer Dataset:")
print(customers)


# 2. Create a K-Means clustering model.

model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)


# 3. Train the model and identify clusters.

clusters = model.fit_predict(customers)


# 4. Display the cluster assigned to each customer.

print("\nCustomer Cluster Assignments:")

for i, cluster in enumerate(clusters):
    print(f"Customer {i + 1}: Cluster {cluster}")


# 5. Display the cluster centers.

print("\nCluster Centers:")
print(model.cluster_centers_)


# 6. Predict the cluster of a new customer.

new_customer = np.array([[70, 13]])

new_cluster = model.predict(new_customer)

print("\nNew Customer Data:", new_customer)
print("Assigned Cluster:", new_cluster[0])
