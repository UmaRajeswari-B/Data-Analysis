import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("student.csv")

# 1. Histogram of Marks
plt.figure(figsize=(8, 5))
plt.hist(df["Marks"], bins=5, edgecolor="black")
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.savefig("histogram.png",dpi=300)
plt.show()


# 2. Bar Chart - Average Marks by Department
avg_marks = df.groupby("Department")["Marks"].mean()

plt.figure(figsize=(8, 5))
plt.bar(avg_marks.index, avg_marks.values, edgecolor="black")
plt.title("Average Marks by Department")
plt.xlabel("Department")
plt.ylabel("Average Marks")
plt.savefig("barchart.png",dpi=300)
plt.show()


# 3. Scatter Plot - StudyHours vs Marks
plt.figure(figsize=(8, 5))
plt.scatter(df["StudyHours"], df["Marks"])
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.savefig("scatterplot.png",dpi=300)
plt.show()


# 4. Box Plot of Marks
plt.figure(figsize=(8, 5))
plt.boxplot(df["Marks"])
plt.title("Box Plot of Student Marks")
plt.ylabel("Marks")
plt.savefig("boxplot.png",dpi=300)
plt.show()
