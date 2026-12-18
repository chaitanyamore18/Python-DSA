# Case Study 1: Problem Statement
# Using the Tips dataset:
# 1. Extract total bill and tip as NumPyarrays. (2 M)
# 2. Detect missing values in tip and total bill. (5 M)
# 3. Fill missing tip with the median. (5 M)
# 4. Rank customers by tip percentage. (5 M)
# 5. Scatter plot: total bill vs tip. (8 M)

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#load the tips dataset
tips = sns.load_dataset('tips') #inbuilt seaborn dataset: tips
# print(tips)

#1. extract total_bill and tip as NumPy arrays
total_bill_np = tips['total_bill'].to_numpy()
tips_np = tips["tip"].to_numpy()
print("total bills[ten records only] : ", total_bill_np[:10])
print("tips[ten records only] ", tips_np[:10])

#2. detect missing val in tip and total_bill
missing_total_bill = tips['total_bill'].isna().sum()
missing_tip = tips['tip'].isna().sum()
print('\nmissing total_bill values:',missing_total_bill)
print('missing tip:',missing_tip)

#3. fill missing tip with median
median_tip = tips['tip'].median()
tips['tip'] = tips['tip'].fillna(median_tip)
print('\nmedian tip:',median_tip)
print('missing tip values after filling:',tips['tip'].isna().sum())

#4. rank customers by tip percentage
tips['tip_percent'] = (tips['tip']/tips['total_bill']) * 100
tips['tip_rank'] = tips['tip_percent'].rank(ascending=False)
print('\ntop 5 ranked customers by tip percentage:')
print(tips[['total_bill','tip','tip_percent','tip_rank']].head())

# 5. Scatter plot: total bill vs tip
plt.figure(figsize=(8, 6))
plt.scatter(tips['total_bill'], tips['tip'], color='teal', alpha=0.7, edgecolors='k')

plt.title('Scatter Plot: Total Bill vs Tip')
plt.xlabel('Total Bill')
plt.ylabel('Tip')
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()