#Write a Python program to calculate the mean, median and mode of student marks and
visualize the results using a histogram.

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

marks = [70 , 75 , 80 , 76 , 82 , 79]

#calculate

mean =np.mean(marks)
median= np.median(marks)
mode= stats.mode(marks , keepdims = False).mode

print("Mean = " , mean)
print("median = ",median)
print("Mode = " , mode)

plt.hist(marks,bins= 5 , edgecolor = "black")

plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.title("Student Marks Histogram")

plt.show()
