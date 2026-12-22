
# ============================================================
# MODULE 4: ADVANCED VISUALIZATION TOOLS
# TOPIC 1: WAFFLE CHARTS
# ============================================================

import matplotlib.pyplot as plt
from pywaffle import Waffle

# ------------------------------------------------------------
# 1. Creating sample data
# ------------------------------------------------------------

# Monthly activities of a student (hours)
activities = {
    "Studying": 40,
    "Sleeping": 35,
    "College": 25,
    "Entertainment": 15,
    "Other": 5
}

# Total = 120 hours

# ------------------------------------------------------------
# 2. Creating a basic Waffle Chart
# ------------------------------------------------------------

fig = plt.figure(
    FigureClass=Waffle,
    rows=10,
    values=activities,
    title={"label": "Weekly Activity Distribution"},
    legend={
        "loc": "upper left",
        "bbox_to_anchor": (1, 1)
    }
)

plt.show()

# Each square represents a portion of the total.
# The chart divides the data into a grid.

# ------------------------------------------------------------
# 3. Customizing the Waffle Chart
# ------------------------------------------------------------

fig = plt.figure(
    FigureClass=Waffle,
    rows=10,
    values=activities,
    title={"label": "Customized Weekly Activities"},
    colors=[
        "royalblue",
        "orange",
        "green",
        "red",
        "purple"
    ],
    legend={
        "loc": "upper left",
        "bbox_to_anchor": (1, 1)
    },
    
)

plt.show()

# colors assigns a different color to each category.
# icons changes the shape used in the waffle chart.

# ------------------------------------------------------------
# 4. Waffle Chart using percentages
# ------------------------------------------------------------

# Monthly expenditure distribution
expenses = {
    "Food": 30,
    "Rent": 40,
    "Transport": 10,
    "Education": 15,
    "Other": 5
}

fig = plt.figure(
    FigureClass=Waffle,
    rows=10,
    values=expenses,
    title={"label": "Monthly Expense Distribution"},
    legend={
        "loc": "upper left",
        "bbox_to_anchor": (1, 1)
    }
)

plt.show()

# ------------------------------------------------------------
# 5. Understanding the percentage distribution
# ------------------------------------------------------------

total = sum(expenses.values())

print("Expense Distribution")
print("--------------------")

for category, value in expenses.items():
    percentage = (value / total) * 100
    print(f"{category}: {percentage:.1f}%")

# ------------------------------------------------------------
# END OF WAFFLE CHARTS
# ============================================================
