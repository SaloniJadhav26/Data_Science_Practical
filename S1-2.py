# Write a Python program to read employee details from a JSON file and perform basic data analysis.

import pandas as pd

df = pd.read_json("S1-2.json")

print("Employee Details: ")
print(df)

print("Employee Names: ")
print(df['Name'])

print("Departments: ")
print(df['Department'])

avg_salary = df['Salary'].mean()
highest_salary = df['Salary'].max()

print("Average Salary = " , avg_salary)
print("Highest salary = " , highest_salary)

print("Department-wise employee count : ")
print(df['Department'].value_counts())