import pandas as pd

# marks = pd.Series([78,82,72,86])
# print(marks)

# series with custom indexes
marks = pd.Series([78,82,72,86], 
        index=['Neha','Rohit','swara','rahul'])
print(marks['Neha'])
print(marks['swara'])

# series operations
print(marks.mean(), marks.max(), marks.min(), marks.sum())