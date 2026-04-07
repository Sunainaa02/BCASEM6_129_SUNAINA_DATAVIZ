import pandas as pd
import matplotlib.pyplot as plt

# Load Iris dataset
df = pd.read_csv("iris.csv")

# If no column names
# df.columns = ["SepalLength", "SepalWidth", "PetalLength", "PetalWidth", "Species"]

# Scatter plot for Sepal Length vs Sepal Width
plt.figure(figsize=(7, 5))
plt.scatter(df["SepalLength"], df["SepalWidth"], c='blue', edgecolor='black', alpha=0.7)
plt.title("Sepal Length vs Sepal Width")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Sepal Width (cm)")
plt.grid(True)
plt.show()