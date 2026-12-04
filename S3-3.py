#To calculate Q1, Q2, Q3 and IQR of employee salaries and display them using a boxplot.

import numpy as np
import matplotlib.pyplot as plt

salary = [10 , 20 , 30 , 40 , 50 , 60 , 70]

q1 = np.percentile(salary , 25)
q2 = np.percentile(salary , 50)
q3 = np.percentile(salary , 75)
iqr = q3-q1

print("Q1 = " , q1)
print("Q2 = " , q2)
print("Q3 = " , q3)
print("IQR = " , iqr)

plt.boxplot(salary)
plt.ylabel("Salary")
plt.title("Quartile and IQR")
plt.show()