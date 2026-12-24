import pandas as pd
data = {
    'Name':['rohan','harshita','chitra','rohan','ameya','chitra'],
    'Marks':[85,75,74,85,91,74],
    'Attendance':[75,56,None,85,72,None]
}
df = pd.DataFrame(data)
print(df)

# #identify null values
# print(df.isnull())

# #count null values
# print(df.isnull().sum())

# #Remove records containing missing values
# clean_df = df.dropna()
# print(clean_df)

# #Fill the missing values
# df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
# print(df)

# df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
# print(df)

# #find duplicate records
# print(df.duplicated())

# #remove duplicate records
# df = df.drop_duplicates(subset=["Name"])
# print(df)