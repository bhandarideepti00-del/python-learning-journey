
# ============================================================
# MODULE 1: BASIC PLOTTING WITH MATPLOTLIB
# ============================================================

import matplotlib.pyplot as plt


# ------------------------------------------------------------
# 1. BASIC LINE PLOT
# ------------------------------------------------------------

days = [1, 2, 3, 4, 5, 6, 7]
temperature = [22, 24, 23, 26, 28, 27, 30]

plt.figure(figsize=(8, 5))

plt.plot(days, temperature)

plt.title("Daily Temperature")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")

plt.grid(True)

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 2. CUSTOMIZING COLORS AND MARKERS
# ------------------------------------------------------------

# color='red' changes the line color.
# marker='o' displays circular markers.
# linestyle='--' creates a dashed line.
# linewidth=2 changes the line thickness.

plt.figure(figsize=(8, 5))

plt.plot(
    days,
    temperature,
    color="red",
    marker="o",
    linestyle="--",
    linewidth=2,
    markersize=7,
    label="Temperature"
)

plt.title("Customized Temperature Plot")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 3. CREATING A BAR CHART
# ------------------------------------------------------------

subjects = ["Math", "Physics", "Computer", "English"]
marks = [85, 78, 92, 88]

plt.figure(figsize=(8, 5))

plt.bar(subjects, marks, color="skyblue")

plt.title("Student Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 4. CREATING A SCATTER PLOT
# ------------------------------------------------------------

# A scatter plot displays the relationship between
# two numerical variables.

study_hours = [1, 2, 3, 4, 5, 6, 7]
exam_marks = [40, 45, 55, 60, 70, 80, 90]

plt.figure(figsize=(8, 5))

plt.scatter(
    study_hours,
    exam_marks,
    color="green",
    marker="o",
    s=80
)

plt.title("Study Hours vs Examination Marks")
plt.xlabel("Study Hours")
plt.ylabel("Examination Marks")

plt.grid(True)

plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# 5. CREATING MULTIPLE PLOTS USING SUBPLOTS
# ------------------------------------------------------------

# plt.subplots() allows multiple plots in one figure.

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# First subplot: Line plot
axes[0].plot(days, temperature, color="blue", marker="o")

axes[0].set_title("Temperature Trend")
axes[0].set_xlabel("Day")
axes[0].set_ylabel("Temperature (°C)")
axes[0].grid(True)

# Second subplot: Bar chart
axes[1].bar(subjects, marks, color="orange")

axes[1].set_title("Subject Marks")
axes[1].set_xlabel("Subject")
axes[1].set_ylabel("Marks")

# Automatically adjust spacing.
plt.tight_layout()

plt.show()


# ------------------------------------------------------------
# 6. SAVING A VISUALIZATION
# ------------------------------------------------------------

# Save a plot to the current working directory.
# bbox_inches='tight' prevents labels from being cut off.

plt.figure(figsize=(8, 5))

plt.plot(days, temperature, marker="o")

plt.title("Temperature Trend")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "temperature_plot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Basic Matplotlib plotting completed!")
print("Temperature plot saved as temperature_plot.png")
