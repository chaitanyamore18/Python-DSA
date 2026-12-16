import pandas as pd
df = pd.read_csv("C:\\DSA py practice\\Python\\numpy and pandas\\sales.csv")
# print(df)

# #Displaying first five records
# print(df.head())

# #Displaying last five records
# print(df.tail())


# #Check the no of rows and columns
# print(df.shape)

# #Understand the column datatype and not- null values
# print(df.info())

# #Statistical summary of the dataset
# print(df.describe())

# #Unique category
# print(df["Category"].unique())

# #Count the occurance of products of each unique category
# print(df["Category"].value_counts())

# #Filtering and sorting

# #product based on price
# exp_product = df[df["Price"]>100]
# print(exp_product)

# #Filtering data based on multiple conditions
# res = df[
#         (df["Category"]=="Electronics") &
#         (df["Price"]>50)
# ]
# print(res)

# #Sort products by price
# sorted_df = df.sort_values(
#     by = "Price",
#     ascending=False
# )
# print(sorted_df)

# #Sort based on multiple column
# sort_df = df.sort_values(
#     by=["Category","Price"],
#     ascending=[True,False]  #asc for category and desc for price
# )
# print(sort_df)

# #create category based on price
# df["Price_category"]=df["Price"].apply(
#     lambda x:"Premium" if x>100
#     else "Medium" if x>=30
#     else "Budget"
# )
# print(df[['Product','Price','Price_category']])

# #discount
# df['Discount']=df['Price']*0.10
# df['Disc_Price']=df['Price']-df['Discount']
# print(df[[
#     'Product', 'Price', 'Discount', 'Disc_Price'
# ]])

# #calculate qty category wise
# category_qty = df.groupby("Category")['Quantity'].sum()
# print(category_qty)

# #calculate multiple aggregate values
# category_report = df.groupby("Category").agg(
#     total_ord=('OrderID','count'),
#     total_qty=('Quantity','sum'),
#     avg_unit_price=('Price','mean')
# )
# print(category_report.round(2))

# # overall sales summary

# print("total revenue: ",df["revenue"].sum())
# print("total quanity sold: ",df["Quantity"].sum())
# print("average revenue per order: ",df["revenue"].mean())
# print("highest order revenue: ",df["revenue"].max())
# print("highest order revenue: ",df["revenue"].min())
# print("total orders: ",df["OrderID"].count())