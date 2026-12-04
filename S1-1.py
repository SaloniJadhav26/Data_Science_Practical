import pandas as pd 
df = pd.read_csv("S1-1.csv")
print(df.columns.tolist())

print("Student details : ")
print(df)

total_students = len(df)
avg_marks = df['Marks'].mean()
above_75 = df[df['Marks']>75]
highest_marks = df['Marks'].max()
lowest_marks = df['Marks'].min()

print("Total students =" , total_students)
print("Average Marks = " , avg_marks)
print("Student scoring above 75:")
print(above_75)
print("Highest Marks = " , highest_marks)
print("Lowest Marks = " , lowest_marks)