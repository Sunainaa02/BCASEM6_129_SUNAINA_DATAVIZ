import pandas as pd

# Load dataset
df = pd.read_csv("heights_weights.csv")   # or any dataset

# Display basic statistical details
print("Basic Statistical Details:\n")
print(df.describe())