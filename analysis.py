import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('sales_data.csv')

print("Total Sales:", df['Sales'].sum())
print("Total Profit:", df['Profit'].sum())
print("\nSales by Product:")
print(df.groupby('Product')['Sales'].sum())
print("\nSales by Region:")
print(df.groupby('Region')['Sales'].sum())

# Graph 1
df.groupby('Product')['Sales'].sum().plot(kind='bar', color=['#1A3A5A','#FF6B6B','#4ECDC4'])
plt.title('Sales by Product')
plt.ylabel('Sales')
plt.savefig('sales_by_product.png')
plt.show()