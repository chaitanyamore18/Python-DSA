import pandas as pd
import matplotlib.pyplot as plt

#read sales data
df = pd.read_csv('C:\\DSA py practice\\Python\\numpy and pandas\\sales.csv')

# print(df)

# #bar chart - category wise revenue
# cat_revenue = df.groupby('Category')['Revenue'].sum()
# print(cat_revenue)
# #visualization
# cat_revenue.plot(
#     kind='bar',
#     color='red',
#     edgecolor='black'
# )
# plt.title('category wise revenue')
# plt.xlabel('category')
# plt.ylabel('revenue')
# plt.xticks(rotation=30)
# plt.show()

# #pie chart - Category wise qty sold
# cat_qty = df.groupby('Category')['Quantity'].sum()
# plt.pie(
#     cat_qty,
#     labels=cat_qty.index,
#     autopct='%1.11f%%',
#     startangle=90
# )
# plt.title('category wise qty sold')
# plt.show()

# #hist = product price distribution
# plt.hist(
#     df['Price'],
#     bins=6,
#     color='orange',
#     edgecolor = 'green'
# )
# plt.title('distribution of product price')
# plt.xlabel('product price')
# plt.ylabel('no. of product')
# plt.show()

# #scatter plot = qty vs revenue
# plt.scatter(
#     df['Quantity'],
#     df['Revenue'],
#     color='green',
#     s=80
# )
# plt.title('qty vs revenue')
# plt.xlabel('quantity')
# plt.ylabel('revenue')
# plt.grid(True)
# plt.show()

#line plot = revenue by order
#Line plot - Revenue by order
# plt.plot(
# 	df["OrderID"],
# 	df["Revenue"],
# 	color="orange",
# 	marker="s"
# )

# plt.title("Revenue Across Orders")
# plt.xlabel("OrderID")
# plt.ylabel("Revenue")
# plt.grid(False)
# plt.show()