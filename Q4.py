import pandas as pd

# Read dataset
df = pd.read_csv("iris.csv")

# If column names are not present, uncomment below:
# df.columns = ["SepalLength", "SepalWidth", "PetalLength", "PetalWidth", "Species"]

# Count number of records for each class
class_counts = df["Species"].value_counts()

print("Number of records for each class:\n")
print(class_counts)