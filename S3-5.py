# Write a Python program to calculate the five-number summary (minimum, Q1, median, Q3
# and maximum) of a dataset and represent it using a boxplot.

import numpy as np
import matplotlib.pyplot as plt

marks =[10 , 20 , 30 , 40 , 50 , 60 , 70]

minimum = np.min(marks)
q1 = np.percentile(marks , 25)
median = np.median(marks)
q3 = np.percentile(marks , 75)
maximum = np.max(marks)

print("Minimum = " , minimum)
print("Q1 = " , q1)
print("Median = ",median)
print("Q3 = " , q3)
print("Maximum = " , maximum)

plt.boxplot(marks)
plt.ylabel("Marks")
plt.title("Five-number Salary")
plt.show()