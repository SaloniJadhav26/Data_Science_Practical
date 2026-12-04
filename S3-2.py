#To calculate the minimum, maximum and range of 
#employee salaries and display the data using a boxplot.

import numpy as np
import matplotlib.pyplot as plt
salary = [20000 , 40000 , 60000]

minimum = np.min(salary)
maximum = np.max(salary)
sal_range = maximum - minimum

print("Minimum Salary = " , minimum)
print("Maximum Salary = " , maximum)
print("Range = " , sal_range)

plt.boxplot(salary)
plt.ylabel("Salary")
plt.title("Employee salary Boxplot")
plt.show()