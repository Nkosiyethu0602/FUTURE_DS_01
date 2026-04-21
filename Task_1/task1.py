import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Sample - Superstore.csv", encoding = 'latin1')
print(df.head())


df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])
print(df.isnull().sum())


df = df.dropna()
df['Month'] = df['Order Date'].dt.to_period('M')



top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=True).head(20)
print(top_products)
top_products.plot(kind='barh')
plt.title("Top 20 product by Sales")
plt.show()

montlhly_sales = df.groupby('Month')['Sales'].sum()
montlhly_sales.plot()
plt.title("Sales Trend Over Time")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

category_profits = df.groupby('Category')['Profit'].sum().sort_values()
category_profits.plot(kind='bar')
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.show()


region_sales = df.groupby('Region')['Sales'].sum()
region_sales.plot(kind ='bar')
plt.title("Sales by Region")
plt.show()


loss_product = df[df['Profit']<0]
loss_product.groupby('Product Name')['Profit'].sum().sort_values().head(20)