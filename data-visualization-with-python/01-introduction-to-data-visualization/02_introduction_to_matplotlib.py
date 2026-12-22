
# ============================================================
# MODULE 1: INTRODUCTION TO MATPLOTLIB
# ============================================================

# Matplotlib is a Python library used for data visualization.
# It allows us to create static, animated, and interactive plots.

# ------------------------------------------------------------
# 1. IMPORTING MATPLOTLIB
# ------------------------------------------------------------

import matplotlib as mpl
import matplotlib.pyplot as plt

# NumPy helps us generate numerical data.
import numpy as np

# Display the installed Matplotlib version.
print("Matplotlib Version:", mpl.__version__)


# ------------------------------------------------------------
# 2. UNDERSTANDING MATPLOTLIB.PYPLOT
# ------------------------------------------------------------

# pyplot is a module inside Matplotlib.
# It provides functions for creating and customizing plots.

# Common pyplot functions:
#
# plt.plot()       -> Creates a line plot
# plt.scatter()    -> Creates a scatter plot
# plt.bar()        -> Creates a bar chart
# plt.title()      -> Adds a title
# plt.xlabel()     -> Labels the X-axis
# plt.ylabel()     -> Labels the Y-axis
# plt.legend()     -> Displays a legend
# plt.grid()       -> Displays grid lines
# plt.show()       -> Displays the plot


# ------------------------------------------------------------
# 3. UNDERSTANDING FIGURES AND AXES
# ------------------------------------------------------------

# Figure:
# The complete window or canvas containing the visualization.

# Axes:
# The actual plotting area where data is displayed.

# Create a figure and an axes object.
fig, ax = plt.subplots(figsize=(8, 5))

# Sample data.
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

# Create a line plot using the axes object.
ax.plot(x, y)

# Add title and axis labels.
ax.set_title("My First Matplotlib Plot")
ax.set_xlabel("X Values")
ax.set_ylabel("Y Values")

# Display grid lines.
ax.grid(True)

# Adjust spacing.
plt.tight_layout()

# Display the visualization.
plt.show()


# ------------------------------------------------------------
# 4. USING NUMPY TO GENERATE DATA
# ------------------------------------------------------------

# np.arange() generates evenly spaced values.
x = np.arange(0, 11, 1)

# Generate corresponding Y values.
y = x ** 2

# Create a new figure.
fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(x, y)

ax.set_title("Square of Numbers")
ax.set_xlabel("Number")
ax.set_ylabel("Square")

ax.grid(True)

plt.tight_layout()
plt.show()


print("Introduction to Matplotlib completed!")
