# To calculate statistical measures of customer age distribution and display the data using a histogram.

import numpy as np
import matplotlib.pyplot as plt 
from scipy import stats

age = [21 , 22 , 30 , 29 , 55 , 44 , 38]

median = np.median(age)
mode = stats.mode(age , keepdims =False).mode
mean = np.mean(age)
maximum = np.max(age)
minimum = np.min(age)

print("Mean age = " , mean)
print("Median age = " , median)
print("Mode age = " , mode)
print("Maximum age = " , maximum)
print("Minimum age = " , minimum)

plt.hist(age , bins =5 , edgecolor = "black")
plt.xlabel("Customer age")
plt.ylabel("Frequency")
plt.title("Customer Age Distribution")
plt.show()