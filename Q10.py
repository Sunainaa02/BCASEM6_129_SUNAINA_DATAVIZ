import numpy as np
import matplotlib.pyplot as plt

# Generate random array of 50 integers
data = np.random.randint(1, 100, 50)

# Create subplots (2x2 layout)
plt.figure(figsize=(12, 8))

# 🔹 Line Chart
plt.subplot(2, 2, 1)
plt.plot(data, color='blue', marker='o', linestyle='-')
plt.title("Line Chart")
plt.xlabel("Index")
plt.ylabel("Value")

# 🔹 Scatter Plot
plt.subplot(2, 2, 2)
plt.scatter(range(len(data)), data, color='red')
plt.title("Scatter Plot")
plt.xlabel("Index")
plt.ylabel("Value")

# 🔹 Histogram
plt.subplot(2, 2, 3)
plt.hist(data, bins=10, color='green', edgecolor='black')
plt.title("Histogram")
plt.xlabel("Value")
plt.ylabel("Frequency")

# 🔹 Box Plot
plt.subplot(2, 2, 4)
plt.boxplot(data, patch_artist=True, boxprops=dict(facecolor='orange'))
plt.title("Box Plot")

# Adjust layout
plt.tight_layout()

# Show all plots
plt.show()