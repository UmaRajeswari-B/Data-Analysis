import pandas as pd

# Load dataset
df = pd.read_csv("student.csv")

# 1. First five rows
print("First Five Rows:")
print(df.head())

# 2. Dataset shape
print("\nDataset Shape:")
print(df.shape)

# 3. Column names, data types and non-null counts
print("\nDataset Information:")
df.info()
