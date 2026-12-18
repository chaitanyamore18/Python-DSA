# Using the car_crashes dataset: 
# 1. Create a NumPy array of total crashes from the dataset. (2 M) 
# 2. Create a Series for alcohol-related crashes (alcohol). (5 M) 
# 3. Check for missing values and fill missing entries in not_distracted using the column mean. (5 M) 
# 4. Select all rows where speeding rate is greater than median. (5 M) 
# 5. Plot a scatter plot of alcohol vs speeding. (8 M) 

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the car_crashes dataset
car_crashes = sns.load_dataset('car_crashes')

# 1. Create a NumPy array of total crashes from the dataset
total_crashes_np = car_crashes['total'].to_numpy()
print("Total crashes (first 10 records):", total_crashes_np[:10])

# 2. Create a Series for alcohol-related crashes (alcohol)
alcohol_series = pd.Series(car_crashes['alcohol'], name='alcohol')
print("\nAlcohol-related crashes Series (first 5 records):")
print(alcohol_series.head())

# 3. Check for missing values and fill missing entries in not_distracted using the column mean
print("\nMissing values in each column:")
print(car_crashes.isna().sum())

mean_not_distracted = car_crashes['not_distracted'].mean()
car_crashes['not_distracted'] = car_crashes['not_distracted'].fillna(mean_not_distracted)
print("\nMean of not_distracted:", mean_not_distracted)
print("Missing values in not_distracted after filling:", car_crashes['not_distracted'].isna().sum())

# 4. Select all rows where speeding rate is greater than median
median_speeding = car_crashes['speeding'].median()
high_speeding = car_crashes[car_crashes['speeding'] > median_speeding]
print("\nMedian speeding rate:",median_speeding)
print("Number of rows with speeding > median:", len(high_speeding))
print(high_speeding[['abbrev', 'total', 'speeding', 'alcohol']].head())

# 5. Plot a scatter plot of alcohol vs speeding
plt.figure(figsize=(8, 6))
plt.scatter(car_crashes['alcohol'], car_crashes['speeding'], color='red', alpha=0.8)

plt.title('Scatter Plot: Alcohol vs Speeding')
plt.xlabel('Alcohol-Related Crashes')
plt.ylabel('Speeding Crashes')
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()