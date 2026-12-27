
# ============================================================
# MODULE 4 - MODEL DEVELOPMENT
# FILE 4: PREDICTION AND DECISION-MAKING
# ============================================================

import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score


# ------------------------------------------------------------
# 1. CREATE THE AUTOMOBILE DATASET
# ------------------------------------------------------------

np.random.seed(42)

number_of_cars = 120

horsepower = np.random.randint(60, 220, number_of_cars)

engine_size = np.random.uniform(1.0, 4.0, number_of_cars)

curb_weight = np.random.randint(1500, 3500, number_of_cars)

highway_mpg = np.random.randint(18, 45, number_of_cars)

price = (
    5000
    + horsepower * 180
    + engine_size * 2000
    + curb_weight * 1.5
    - highway_mpg * 100
    + np.random.normal(0, 2500, number_of_cars)
)

df = pd.DataFrame({
    "horsepower": horsepower,
    "engine_size": engine_size,
    "curb_weight": curb_weight,
    "highway_mpg": highway_mpg,
    "price": price.round(2)
})

print("AUTOMOBILE DATASET")

print(df.head())


# ------------------------------------------------------------
# 2. SELECT FEATURES AND TARGET
# ------------------------------------------------------------

features = [
    "horsepower",
    "engine_size",
    "curb_weight",
    "highway_mpg"
]

X = df[features]

y = df["price"]


# ------------------------------------------------------------
# 3. SPLIT DATA INTO TRAINING AND TESTING SETS
# ------------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# ------------------------------------------------------------
# 4. TRAIN THE MODEL
# ------------------------------------------------------------

model = LinearRegression()

model.fit(X_train, y_train)

print("\nMODEL TRAINED SUCCESSFULLY!")


# ------------------------------------------------------------
# 5. EVALUATE THE MODEL
# ------------------------------------------------------------

test_predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, test_predictions)

r2 = r2_score(y_test, test_predictions)

print("\nMODEL EVALUATION")

print("Mean Absolute Error:", mae)

print("R-squared:", r2)


# ------------------------------------------------------------
# 6. PREDICT THE PRICE OF A NEW AUTOMOBILE
# ------------------------------------------------------------

# New automobile specifications.
#
# The feature names and order must match the training data.

new_car = pd.DataFrame({
    "horsepower": [150],
    "engine_size": [2.0],
    "curb_weight": [2800],
    "highway_mpg": [30]
})

predicted_price = model.predict(new_car)

print("\nNEW AUTOMOBILE SPECIFICATIONS")

print(new_car)

print("\nPREDICTED AUTOMOBILE PRICE")

print(round(predicted_price[0], 2))


# ------------------------------------------------------------
# 7. PREDICT PRICES FOR MULTIPLE AUTOMOBILES
# ------------------------------------------------------------

new_cars = pd.DataFrame({
    "horsepower": [100, 150, 180],
    "engine_size": [1.5, 2.0, 3.0],
    "curb_weight": [2000, 2800, 3200],
    "highway_mpg": [35, 30, 24]
})

predicted_prices = model.predict(new_cars)

new_cars["Predicted_Price"] = predicted_prices.round(2)

print("\nPREDICTIONS FOR MULTIPLE AUTOMOBILES")

print(new_cars)


# ------------------------------------------------------------
# 8. PREDICTION AND DECISION-MAKING
# ------------------------------------------------------------

# Example business scenario:
#
# A dealer estimates the purchase cost of a vehicle.
# The trained model estimates its market price.
#
# We compare the predicted price with the purchase cost.
#
# This is only an illustrative decision rule.
# A real business must also consider taxes, repairs,
# demand, uncertainty, and other costs.

purchase_cost = 25000

predicted_market_price = predicted_price[0]

estimated_margin = predicted_market_price - purchase_cost

print("\nBUSINESS DECISION ANALYSIS")

print("Estimated Purchase Cost:", purchase_cost)

print("Predicted Market Price:", round(predicted_market_price, 2))

print("Estimated Price Difference:", round(estimated_margin, 2))

if estimated_margin > 0:

    print("\nThe predicted market price is above the purchase cost.")

    print("The vehicle may be worth further consideration.")

elif estimated_margin < 0:

    print("\nThe predicted market price is below the purchase cost.")

    print("The proposed purchase requires further evaluation.")

else:

    print("\nThe predicted market price equals the purchase cost.")


# ------------------------------------------------------------
# 9. COMPARE TEST PREDICTIONS WITH ACTUAL PRICES
# ------------------------------------------------------------

comparison = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": test_predictions.round(2)
})

comparison["Prediction Error"] = (
    comparison["Actual Price"] -
    comparison["Predicted Price"]
)

print("\nTEST DATA PREDICTION COMPARISON")

print(comparison.head(10))


print("\nPREDICTION AND DECISION-MAKING COMPLETED!")
