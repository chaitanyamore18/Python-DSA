import pandas as pd

# #merging 2 df
# students = pd.DataFrame({
#     'Rno':[101,102,103],
#     'Name':['ashish','charu','dev']
# })

# marks=pd.DataFrame({
#     'Rno':[101,102,103],
#     'Python':[78,65,85],
#     'DSA':[55,66,67]
# })

merged_df = pd.merge(students, marks, on='Rno', how='left')
print(merged_df)