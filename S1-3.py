import pandas as pd

df = pd.read_csv("S1-3.csv")

print("Product Details: ")
print(df)

total_sales = df['Sales'].sum()

highest_product = df.groupby('Product')['Sales'].sum()

print("Total Sales = ",total_sales)

print("Product-wise Sales : ")
print(highest_product)

print("Higest selling Product : ")
print(highest_product.idxmax())

stored_data = df.sort_values(by= 'Sales' , ascending=False)

print("stored sales records : ")
print(stored_data)