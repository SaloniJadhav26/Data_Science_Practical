# To clean a CSV dataset by handling missing values, removing duplicates, and saving the cleaned dataset into a new CSV file

import pandas as pd

df = pd.read_csv("S1-5.csv")

print("Original Data : ")
print(df)

print("Missing Values : ")
print(df.isnull().sum())

df = df.drop_duplicates()

df['Age'] = df['Age'].fillna(df['Age'].mean())

df.to_csv("cleaned_data.csv" , index=False)

print("Cleaned Data : ")
print(df)