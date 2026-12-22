
# ============================================================
# MODULE 3: SPECIALIZED VISUALIZATION TOOLS
# TOPIC 4: BUBBLE PLOTS
# ============================================================

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ------------------------------------------------------------
# 1. Creating sample data
# ------------------------------------------------------------

# Each observation represents a city.

cities = [
    "City A",
    "City B",
    "City C",
    "City D",
    "City E",
    "City F"
]

# X-axis: Average monthly income
income = [20000, 30000, 40000, 50000, 60000, 70000]

# Y-axis: Average monthly expenditure
expenditure = [15000, 22000, 28000, 35000, 42000, 48000]

# Third variable: Population (in thousands)
population = [20, 35, 50, 65, 80, 100]

# ------------------------------------------------------------
# 2. Basic Bubble Plot
# ------------------------------------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    income,
    expenditure,
    s=np.array(population) * 8,
    alpha=0.5
)

plt.title("City Income vs Expenditure")
plt.xlabel("Average Monthly Income")
plt.ylabel("Average Monthly Expenditure")
plt.show()

# s controls the area of the bubbles.
# Larger bubbles represent larger populations.

# ------------------------------------------------------------
# 3. Customized Bubble Plot
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.scatter(
    income,
    expenditure,
    s=np.array(population) * 8,
    c=population,
    cmap="viridis",
    alpha=0.6,
    edgecolors="black"
)

plt.colorbar(label="Population (Thousands)")

plt.title("Bubble Plot of City Income and Expenditure")
plt.xlabel("Average Monthly Income")
plt.ylabel("Average Monthly Expenditure")
plt.grid(True)
plt.show()

# c maps population to color.
# cmap defines the color map.
# color intensity gives another visual indication
# of population.

# ------------------------------------------------------------
# 4. Adding City Labels
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.scatter(
    income,
    expenditure,
    s=np.array(population) * 8,
    alpha=0.5
)

for i, city in enumerate(cities):
    plt.annotate(
        city,
        (income[i], expenditure[i]),
        xytext=(5, 5),
        textcoords="offset points"
    )

plt.title("Bubble Plot with City Labels")
plt.xlabel("Average Monthly Income")
plt.ylabel("Average Monthly Expenditure")
plt.show()

# ------------------------------------------------------------
# 5. Bubble Plot using Pandas
# ------------------------------------------------------------

df = pd.DataFrame({
    "City": cities,
    "Income": income,
    "Expenditure": expenditure,
    "Population": population
})

df.plot(
    kind="scatter",
    x="Income",
    y="Expenditure",
    s=df["Population"] * 8,
    alpha=0.5,
    figsize=(9, 6),
    title="Bubble Plot using Pandas"
)

plt.show()

# ------------------------------------------------------------
# 6. Displaying the Dataset
# ------------------------------------------------------------

print("\nCity Dataset")
print(df)

# ------------------------------------------------------------
# END OF BUBBLE PLOTS
# ============================================================
