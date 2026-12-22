
# ============================================================
# MODULE 1: INTRODUCTION TO DATA VISUALIZATION
# ============================================================

# Data visualization is the graphical representation of data.
# It helps us identify patterns, trends, relationships,
# and distributions in datasets.

# ------------------------------------------------------------
# 1. WHY DO WE NEED DATA VISUALIZATION?
# ------------------------------------------------------------

# Imagine we have monthly sales data.

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12000, 15000, 13500, 18000, 22000, 25000]

print("Monthly Sales Data")
print("------------------")

for month, amount in zip(months, sales):
    print(f"{month}: Rs. {amount}")


# Looking at numbers alone can make it difficult to
# understand how sales are changing.

# A visualization makes the trend easier to understand.


# ------------------------------------------------------------
# 2. COMMON TYPES OF DATA VISUALIZATION
# ------------------------------------------------------------

visualization_types = {
    "Line Plot": "Shows trends and changes over time.",
    "Bar Chart": "Compares values across categories.",
    "Histogram": "Shows the distribution of numerical data.",
    "Scatter Plot": "Shows relationships between two variables.",
    "Pie Chart": "Shows proportions of a whole.",
    "Box Plot": "Displays distribution and potential outliers."
}

print("\nCommon Visualization Types")
print("--------------------------")

for chart, purpose in visualization_types.items():
    print(f"{chart}: {purpose}")


# ------------------------------------------------------------
# 3. CHOOSING THE APPROPRIATE VISUALIZATION
# ------------------------------------------------------------

# Example 1: Sales over six months
# Suitable chart: Line Plot

# Example 2: Comparing sales between departments
# Suitable chart: Bar Chart

# Example 3: Distribution of students' examination marks
# Suitable chart: Histogram

# Example 4: Relationship between study hours and marks
# Suitable chart: Scatter Plot


# ------------------------------------------------------------
# 4. IMPORTANT PRINCIPLES OF DATA VISUALIZATION
# ------------------------------------------------------------

principles = [
    "Choose an appropriate chart for the data.",
    "Use clear and meaningful titles.",
    "Label the X-axis and Y-axis.",
    "Avoid unnecessary visual elements.",
    "Use colors consistently.",
    "Make the visualization easy to interpret."
]

print("\nPrinciples of Effective Data Visualization")
print("------------------------------------------")

for number, principle in enumerate(principles, start=1):
    print(f"{number}. {principle}")


print("\nIntroduction to Data Visualization completed!")
