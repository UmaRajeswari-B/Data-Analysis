import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Maths": [85, 90, 75, 60, 95, 80, 70, 88],
    "Science": [80, 92, 78, 65, 96, 82, 72, 85],
    "English": [75, 85, 80, 70, 90, 78, 68, 88],
    "Attendance": [90, 95, 85, 70, 98, 88, 75, 92]
}

df = pd.DataFrame(data)
print(df)
numeric_df = df.select_dtypes(include='number')
corr = numeric_df.corr()

plt.figure(figsize=(7, 5))
plt.imshow(corr, cmap='coolwarm', vmin=-1, vmax=1)
plt.colorbar(label='Correlation')
plt.xticks(range(len(corr.columns)), corr.columns,
           rotation=45)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.show()
