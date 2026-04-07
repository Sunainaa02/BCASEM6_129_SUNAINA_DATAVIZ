import pandas as pd
import matplotlib.pyplot as plt

# Load Iris dataset
df = pd.read_csv("iris.csv")

# If dataset has no column names
# df.columns = ["SepalLength", "SepalWidth", "PetalLength", "PetalWidth", "Species"]

# Count frequency of each species
species_counts = df["Species"].value_counts()

# Bar plot
plt.figure(figsize=(6, 5))
species_counts.plot(kind='bar', color=['skyblue', 'lightgreen', 'orange'])
plt.title("Frequency of Iris Species")
plt.xlabel("Species")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)
plt.show()