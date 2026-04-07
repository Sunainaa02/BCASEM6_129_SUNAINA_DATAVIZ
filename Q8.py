import pandas as pd

# Load dataset
df = pd.read_csv("heights_weights.csv")   # or any dataset

# Number of observations (rows)
print("Number of Observations (Rows):", df.shape[0])

# Number of columns
print("Number of Columns:", df.shape[1])

# Total missing values in dataset
print("\nTotal Missing Values:")
print(df.isnull().sum())

# Total missing values (overall count)
print("\nTotal Missing Values (Overall):", df.isnull().sum().sum())

# Check for NaN values (same as missing in pandas)
print("\nNaN Values in Dataset:")
print(df.isna().sum())