import matplotlib.pyplot as plt
import numpy as np
departments = ['IT', 'CSE', 'ECE', 'EEE']

students = [45, 50, 35, 30]

plt.bar(departments, students)

plt.title('Students by Department')

plt.xlabel('Department')

plt.ylabel('Number of Students')

plt.show()