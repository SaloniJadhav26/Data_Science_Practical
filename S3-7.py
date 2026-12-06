# Write a Python program to calculate the mean, median and mode of monthly sales and compare them using a bar chart.
 
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

sales=[2000 , 4000 , 3500]

mean = np.mean(sales)
median = np.median(sales)
mode = stats.mode(sales , keepdims = False).mode

#round a number with 2 decimal eg: 123.555555  -> 123.55
print("Mean = " ,round(mean,2) )
print("median = " , median)
print("mode = " , mode)

names = ["Jan" , "Feb" , "March"]

plt.bar(names , sales , edgecolor = "black")

plt.xlabel("Names")
plt.ylabel("Sales")
plt.title("Monthly Sales")

plt.show()
