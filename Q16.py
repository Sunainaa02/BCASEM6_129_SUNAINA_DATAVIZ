import pandas as pd
import matplotlib.pyplot as plt

# Load Iris dataset
df = pd.read_csv("iris.csv")

# If dataset has no column names
# df.columns = ["SepalLength", "SepalWidth", "PetalLength", "PetalWidth", "Species"]

# Scatter plot to show relationship
plt.figure(figsize=(7, 5))
plt.scatter(df["PetalLength"], df["PetalWidth"], c='green', edgecolor='black', alpha=0.7)
plt.title("Relationship between Petal Length and Petal Width")
plt.xlabel("Petal Length (cm)")
plt.ylabel("Petal Width (cm)")
plt.grid(True)
plt.show()