import pandas as pd

# Load dataset
df = pd.read_csv("heights_weights.csv")   # change file name if needed

# Display first 10 rows
print("First 10 rows:\n")
print(df.head(10))

# Display last 10 rows
print("\nLast 10 rows:\n")
print(df.tail(10))

# Display 20 random rows
print("\nRandom 20 rows:\n")
print(df.sample(20))