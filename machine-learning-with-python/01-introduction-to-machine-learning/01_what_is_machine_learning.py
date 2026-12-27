
# Module 1: Introduction to Machine Learning
# File 1: Understanding Machine Learning

# Traditional programming:
# We manually define a rule to calculate the price.

def calculate_price(size):
    return size * 250


house_size = 1000
traditional_price = calculate_price(house_size)

print("Traditional Programming")
print("House size:", house_size, "sq. ft.")
print("Predicted price:", traditional_price)


# Machine Learning concept:
# We provide examples of house sizes and their prices.
# A simple mathematical relationship is estimated from the examples.

house_sizes = [800, 1000, 1200, 1500]
house_prices = [200000, 250000, 300000, 375000]

# Calculate the price per square foot from the training examples.
price_per_sqft = sum(
    price / size
    for size, price in zip(house_sizes, house_prices)
) / len(house_sizes)

# Use the learned relationship to estimate a new price.
new_house_size = 1300
predicted_price = new_house_size * price_per_sqft

print("\nLearning from Data")
print("Training examples:", len(house_sizes))
print("Learned price per sq. ft.:", price_per_sqft)
print("New house size:", new_house_size)
print("Estimated price:", predicted_price)
