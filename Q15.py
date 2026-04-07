import pandas as pd
import matplotlib.pyplot as plt

# Load Iris dataset
df = pd.read_csv("iris.csv")

# If dataset has no column names
# df.columns = ["SepalLength", "SepalWidth", "PetalLength", "PetalWidth", "Species"]

# Histogram of species counts
plt.figure(figsize=(6, 5))
plt.hist(df["Species"], bins=3, color=['skyblue','lightgreen','orange'], edgecolor='black')
plt.title("Histogram of Iris Species")
plt.xlabel("Species")
plt.ylabel("Frequency")
plt.show()