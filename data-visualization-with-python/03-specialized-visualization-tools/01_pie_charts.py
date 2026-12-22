
# ============================================================
# MODULE 3: SPECIALIZED VISUALIZATION TOOLS
# TOPIC 1: PIE CHARTS
# ============================================================

import matplotlib.pyplot as plt
import pandas as pd

# ------------------------------------------------------------
# 1. Creating sample data
# ------------------------------------------------------------

# Monthly expenses of a student
categories = ["Food", "Transport", "Education", "Rent", "Other"]
expenses = [5000, 2000, 3000, 8000, 2000]

# ------------------------------------------------------------
# 2. Basic Pie Chart
# ------------------------------------------------------------

plt.figure(figsize=(7, 7))

plt.pie(expenses)

plt.title("Monthly Expenses Distribution")
plt.show()

# ------------------------------------------------------------
# 3. Pie Chart with Labels
# ------------------------------------------------------------

plt.figure(figsize=(8, 8))

plt.pie(
    expenses,
    labels=categories,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Monthly Expenses by Category")
plt.show()

# autopct displays the percentage of each category.
# startangle rotates the chart.

# ------------------------------------------------------------
# 4. Exploded Pie Chart
# ------------------------------------------------------------

# Highlight the largest expense: Rent
explode = [0, 0, 0, 0.1, 0]

plt.figure(figsize=(8, 8))

plt.pie(
    expenses,
    labels=categories,
    autopct="%1.1f%%",
    explode=explode,
    shadow=True,
    startangle=90
)

plt.title("Exploded Pie Chart of Monthly Expenses")
plt.show()

# explode separates a slice from the rest of the pie.

# ------------------------------------------------------------
# 5. Donut Chart
# ------------------------------------------------------------

plt.figure(figsize=(8, 8))

plt.pie(
    expenses,
    labels=categories,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4}
)

plt.title("Monthly Expenses - Donut Chart")
plt.show()

# A donut chart is a pie chart with a hole in the center.

# ------------------------------------------------------------
# 6. Creating a Pie Chart using Pandas
# ------------------------------------------------------------

expense_data = pd.Series(
    expenses,
    index=categories
)

expense_data.plot(
    kind="pie",
    autopct="%1.1f%%",
    figsize=(8, 8),
    ylabel=""
)

plt.title("Expense Distribution using Pandas")
plt.show()

# ------------------------------------------------------------
# 7. Understanding the total and percentages
# ------------------------------------------------------------

total_expense = sum(expenses)

print("Total Monthly Expense:", total_expense)

for category, amount in zip(categories, expenses):
    percentage = (amount / total_expense) * 100
    print(f"{category}: {amount} ({percentage:.1f}%)")

# ------------------------------------------------------------
# END OF PIE CHARTS
# ============================================================
