#Write a Python program to calculate the variance and standard deviation of student marks
#and visualize the distribution using a histogram.

import numpy as np
import matplotlib.pyplot as plt

marks = [70 , 55 , 80 , 63 , 89]

variance = np.var(marks)
std = np.std(marks)

print("Variance = " , round(variance , 2))
print("Standard Deviation = " , round(std , 2))

plt.hist(marks , bins = 5 ,edgecolor="black")

plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.title("Student Marks distribution")

plt.show()