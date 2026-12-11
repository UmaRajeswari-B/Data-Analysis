
import pandas as pd

df = pd.read_csv("student_performance.csv")

# 1. Correlation Matrix
print("1. Correlation Matrix:")
print(df[["StudyHours", "Marks"]].corr())


# 2. Average Marks by Department
print("\n2. Average Marks by Department:")
print(df.groupby("Department")["Marks"].mean())


# 3. Study Hours and Marks
print("\n3. Study Hours vs Marks:")
print(df["StudyHours"].corr(df["Marks"]))


# 4. Attendance
print("\n4. Attendance vs Marks:")
if "Attendance" in df.columns:
    print(df["Attendance"].corr(df["Marks"]))
else:
    print("Attendance column is not available.")


# 5. Count
print("\n5. Count:")
print(df["Marks"].count())


# 6. Median
print("\n6. Median:")
print(df["Marks"].median())


# 7. Descriptive Statistics
print("\n7. Descriptive Statistics:")
print(df["Marks"].describe())


# 8. Identify Outliers
Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[
    (df["Marks"] < lower) |
    (df["Marks"] > upper)
]

print("\n8. Potential Outliers:")
print(outliers)
