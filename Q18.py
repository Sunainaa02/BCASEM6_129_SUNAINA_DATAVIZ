import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load Iris dataset
df = pd.read_csv("iris.csv")

# If no column names
# df.columns = ["SepalLength", "SepalWidth", "PetalLength", "PetalWidth", "Species"]

# Set plot style
sns.set(style="whitegrid")

# Create box plots for each feature grouped by Species
features = ["SepalLength", "SepalWidth", "PetalLength", "PetalWidth"]

plt.figure(figsize=(15, 10))

for i, feature in enumerate(features, 1):
    plt.subplot(2, 2, i)
    sns.boxplot(x="Species", y=feature, data=df, palette="Set2")
    plt.title(f"{feature} Distribution by Species")

plt.tight_layout()
plt.show()