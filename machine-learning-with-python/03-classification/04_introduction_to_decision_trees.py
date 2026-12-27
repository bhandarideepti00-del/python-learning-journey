"""
Module 3: Classification
File 4: Introduction to Decision Trees

Goal:
Understand the basic structure and logic
of a decision tree.
"""

# --------------------------------------------------
# 1. A simple decision-making example
# --------------------------------------------------

# Imagine a simple system that predicts whether
# a student will pass based on study hours.

def predict_result(study_hours):

    if study_hours >= 4:
        return "Pass"

    else:
        return "Fail"


# --------------------------------------------------
# 2. Test the decision-making function
# --------------------------------------------------

students = [2, 3, 4, 5, 6, 7]

for hours in students:

    result = predict_result(hours)

    print(
        f"Study Hours: {hours} --> "
        f"Predicted Result: {result}"
    )


# --------------------------------------------------
# 3. Decision tree terminology
# --------------------------------------------------

print("\nDecision Tree Concepts")

print("Root Node: The first decision in a tree.")

print("Internal Node: A decision point inside the tree.")

print("Branch: The outcome of a decision.")

print("Leaf Node: The final prediction.")

print("Splitting: Dividing data into smaller groups.")

print("Pruning: Removing unnecessary branches to "
      "reduce complexity.")


# --------------------------------------------------
# 4. Understand impurity
# --------------------------------------------------

# A decision tree tries to create groups containing
# observations from the same class.

# Gini impurity measures how mixed the classes are.
#
# Gini = 1 - sum(p_i ** 2)
#
# p_i represents the proportion of observations
# belonging to class i.

# Entropy measures uncertainty.
#
# Entropy = -sum(p_i * log2(p_i))
#
# A pure group has:
# Gini impurity = 0
# Entropy = 0

print("\nDecision trees can use:")
print("1. Gini Impurity")
print("2. Entropy and Information Gain")