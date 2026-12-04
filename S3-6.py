#To calculate the 25th, 50th and 75th percentiles of employee salaries and display them using a boxplot.

import numpy as np
import matplotlib.pyplot as plt

salary = [20000 , 38000 , 10000]

p25 = np.percentile(salary , 25)
p50 = np.percentile(salary , 50)
p75 = np.percentile(salary , 75)

print("25th percentile = " , p25)
print("50th percentile = " , p50)
print("75th percentile = " , p75)

plt.boxplot(salary)
plt.ylabel("Employee salary")
plt.title("Salary Percentile")
plt.show()