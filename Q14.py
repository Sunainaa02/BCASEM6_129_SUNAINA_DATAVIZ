import pandas as pd
import matplotlib.pyplot as plt

# Load Iris dataset
df = pd.read_csv("iris.csv")

# If dataset has no column names
# df.columns = ["SepalLength", "SepalWidth", "PetalLength", "PetalWidth", "Species"]

# Count frequency of each species
species_counts = df["Species"].value_counts()

# Pie plot
plt.figure(figsize=(6, 6))
plt.pie(species_counts, labels=species_counts.index, 
        autopct='%1.1f%%', colors=['skyblue', 'lightgreen', 'orange'],
        startangle=90, shadow=True)
plt.title("Frequency of Iris Species")
plt.show()