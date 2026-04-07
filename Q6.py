import pandas as pd

# Load dataset
df = pd.read_csv("heights_weights.csv")   # or any dataset

# Shape of dataframe (rows, columns)
print("Shape of DataFrame:", df.shape)

# Size of dataframe (total elements = rows × columns)
print("Size of DataFrame:", df.size)

# Datatypes of each column
print("\nData Types:\n")
print(df.dtypes)