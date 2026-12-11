
import pandas as pd

# Load dataset
df = pd.read_csv("students.csv")

# 1. First five rows
print("First Five Rows:")
print(df.head())

# 2. Dataset shape
print("\nDataset Shape:")
print(df.shape)

# 3. Column names, data types and non-null counts
print("\nDataset Information:")
df.info()

# 4. Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 5. Duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# 6. Descriptive statistics
print("\nDescriptive Statistics:")
print(df.describe())
