# import numpy as np
# marks = np.array([
#     [75,82,72,86],
#     [65,70,72,75],
#     [88,92,85,74],
#     [35,55,42,63]
# ])
# print(marks)

import pandas as pd
data = {
    "Python":[78,82,72,86],
    "DSA" :[38,70,72,75],
    "ADBMS" : [88,92,85,74],
    "NT" :[35,55,42,63]
}
df = pd.DataFrame(data)
# print(df)
# print(df.shape) #rows and cols
# print(df.columns)
# print(df.index)
# print(df.size)
# print(df.dtypes)

# selecting rows and cols
# selecting 1 col
print(df['Python'])
# selecting rows
print(df.loc[3])
print(df.loc[1:2])
print(df.loc[0,'Python'])