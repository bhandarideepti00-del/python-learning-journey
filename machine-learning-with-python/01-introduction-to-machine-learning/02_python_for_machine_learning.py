
# Module 1: Introduction to Machine Learning
# File 2: Python for Machine Learning

import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression


# 1. NumPy: Numerical Computing

print("NUMPY")

house_sizes = np.array([800, 1000, 1200, 1500])

print("House sizes:", house_sizes)
print("Average size:", np.mean(house_sizes))
print("Largest size:", np.max(house_sizes))


# 2. Pandas: Data Manipulation

print("\nPANDAS")

data = {
    "House_Size": [800, 1000, 1200, 1500],
    "House_Price": [200000, 250000, 300000, 375000]
}

df = pd.DataFrame(data)

print(df)
print("\nDataset information:")
print(df.describe())


# 3. Scikit-learn: Machine Learning

print("\nSCIKIT-LEARN")

X = df[["House_Size"]]
y = df["House_Price"]

# Split the dataset into training and testing data.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# Create and train a linear regression model.
model = LinearRegression()
model.fit(X_train, y_train)

# Predict the price of a new house.
new_house = pd.DataFrame({"House_Size": [1300]})
prediction = model.predict(new_house)

print("Predicted price for a 1300 sq. ft. house:")
print(prediction[0])
