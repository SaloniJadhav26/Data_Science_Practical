import pandas as pd 

df = pd.read_json("S1-4.json")

print("Original Data : ")
print(df)

print("Missing values : ")
print(df.isnull().sum())

df = df.drop_duplicates()

df['Age'] = df['Age'].fillna(df['Age'].mean())

df['Gender'] = df['Gender'].map({'Female': 0 , 'Male': 1})

print ("Cleaned Data : ")
print(df)