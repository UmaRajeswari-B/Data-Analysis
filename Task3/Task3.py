import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("student.csv")


# 1. Calculate Correlation Matrix

print("\n--- Correlation Matrix ---")

corr = df[['Age', 'Maths', 'Science', 'English']].corr()

print(corr)

# Correlation Heatmap using Matplotlib

plt.figure(figsize=(7, 5))

plt.imshow(corr, cmap='coolwarm')

plt.colorbar()

plt.xticks(range(len(corr.columns)), corr.columns)
plt.yticks(range(len(corr.columns)), corr.columns)

for i in range(len(corr.columns)):
    for j in range(len(corr.columns)):
        plt.text(j, i, round(corr.iloc[i, j], 2),
                 ha='center', va='center')

plt.title("Correlation Matrix")
plt.savefig("correlation_matrix.png")
plt.show()


# 2. Compare Average Marks

df['Average'] = df[['Maths', 'Science', 'English']].mean(axis=1)

print("\n--- Average Marks ---")

print(df.groupby('Name')['Average'].agg(
    ['count', 'mean', 'median']
))

avg_marks = df.groupby('Name')['Average'].mean()

plt.figure(figsize=(8, 5))

plt.bar(avg_marks.index, avg_marks.values)

plt.title("Average Marks Comparison")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")

plt.xticks(rotation=45)
plt.savefig("average_marks.png")
plt.show()


# 3. Explore Subject Relationships

# Maths vs Science

plt.figure(figsize=(6, 4))

plt.scatter(df['Maths'], df['Science'])

plt.title("Maths vs Science")
plt.xlabel("Maths Marks")
plt.ylabel("Science Marks")
plt.savefig("maths_science.png")
plt.show()


# Science vs English

plt.figure(figsize=(6, 4))

plt.scatter(df['Science'], df['English'])

plt.title("Science vs English")
plt.xlabel("Science Marks")
plt.ylabel("English Marks")
plt.savefig("science_english.png")
plt.show()


# 4. Identify Unusual Observations

print("\n--- Unusual Observations ---")

Q1 = df[['Maths', 'Science', 'English']].quantile(0.25)

Q3 = df[['Maths', 'Science', 'English']].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR

upper = Q3 + 1.5 * IQR

outliers = (
    (df[['Maths', 'Science', 'English']] < lower) |
    (df[['Maths', 'Science', 'English']] > upper)
).any(axis=1)

print(df[outliers])


# Missing Values

print("\n--- Missing Values ---")

print(df.isnull().sum())


# Duplicate Records

print("\n--- Duplicate Records ---")

print(df.duplicated().sum())


# 5. Three Evidence-Based Findings

print("\n--- Three Findings ---")

print("1. Maths and Science marks show a positive correlation.")

print("2. Average marks help compare students' academic performance.")

print("3. Student marks vary across Maths, Science and English.")


# Limitation

print("\n--- Limitation ---")

print("The dataset contains only 10 records. Therefore, findings cannot be generalized to all students.")