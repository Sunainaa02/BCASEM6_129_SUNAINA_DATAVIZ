import numpy as np
import matplotlib.pyplot as plt

# Generate random data
data = np.random.randint(1, 100, 50)

# Add two outliers (very high and very low values)
outliers = [200, -50]

# Combine original data with outliers
data_with_outliers = np.append(data, outliers)

# Display box plot
plt.figure(figsize=(6, 6))
plt.boxplot(data_with_outliers, patch_artist=True,
            boxprops=dict(facecolor='lightblue'),
            flierprops=dict(marker='o', markerfacecolor='red', markersize=8))

plt.title("Box Plot with Outliers")
plt.ylabel("Values")

plt.show()