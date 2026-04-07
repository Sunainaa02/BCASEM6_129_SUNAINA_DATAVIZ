import pandas as pd

# Load dataset
df = pd.read_csv("heights_weights.csv")

# Calculate BMI (Weight / Height^2)
df["BMI"] = df["Weight"] / (df["Height"] ** 2)

# Display first few rows
print("DataFrame with BMI column:\n")
print(df.head())