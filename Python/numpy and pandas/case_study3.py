# Case Study: Penguin Species Analysis
# Using the penguins dataset:

# 1. Create a NumPy array of flipper_length_mm and display
#    its shape, size and data type. (3 M)

# 2. Create a Pandas Series for body_mass_g and display
#    head(), tail() and describe(). (4 M)

# 3. Check missing values in all columns and display
#    the total missing values. (3 M)

# 4. Fill missing values in body_mass_g using the column median. (4 M)

# 5. Calculate mean, median, maximum and minimum of
#    flipper_length_mm. (4 M)

# 6. Select all penguins whose body_mass_g is greater than
#    the mean and flipper_length_mm is greater than 200. (5 M)

# 7. Create a new column called weight_category:
#    If body_mass_g > 4500, assign 'Heavy'.
#    Otherwise assign 'Light'. (4 M)

# 8. Group penguins by species and calculate the average
#    body_mass_g and flipper_length_mm. (5 M)

# 9. Find the top 10 penguins with the highest body mass. (5 M)

# 10. Create a scatter plot of bill_length_mm vs bill_depth_mm.
#     Use different colours for each species. (8 M)

# 11. Create a bar chart showing average body mass of each species. (5 M)

# 12. Create a histogram showing the distribution of flipper_length_mm. (5 M)


import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset('penguins')

# 1. NumPy array
flipper_np = penguins['flipper_length_mm'].to_numpy()

print("NumPy Array:")
print(flipper_np)
print("Shape:", flipper_np.shape)
print("Size:", flipper_np.size)
print("Data Type:", flipper_np.dtype)


# 2. Pandas Series
body_series = pd.Series(penguins['body_mass_g'], name='body_mass_g')

print("\nFirst 5:")
print(body_series.head())

print("\nLast 5:")
print(body_series.tail())

print("\nStatistics:")
print(body_series.describe())


# 3. Missing values
print("\nMissing Values:")
print(penguins.isnull().sum())

print("\nTotal Missing Values:")
print(penguins.isnull().sum().sum())


# 4. Fill missing values
median_mass = penguins['body_mass_g'].median()

penguins['body_mass_g'] = penguins['body_mass_g'].fillna(median_mass)

print("\nMedian:", median_mass)
print("Missing After Filling:",
      penguins['body_mass_g'].isnull().sum())


# 5. Statistical calculations
print("\nFlipper Length Statistics:")
print("Mean:", penguins['flipper_length_mm'].mean())
print("Median:", penguins['flipper_length_mm'].median())
print("Maximum:", penguins['flipper_length_mm'].max())
print("Minimum:", penguins['flipper_length_mm'].min())


# 6. Filtering
mean_mass = penguins['body_mass_g'].mean()

result = penguins[
    (penguins['body_mass_g'] > mean_mass) &
    (penguins['flipper_length_mm'] > 200)
]

print("\nFiltered Penguins:")
print(result[['species', 'body_mass_g', 'flipper_length_mm']])


# 7. Conditional column
penguins['weight_category'] = np.where(
    penguins['body_mass_g'] > 4500,
    'Heavy',
    'Light'
)

print("\nWeight Categories:")
print(penguins[['species', 'body_mass_g', 'weight_category']])


# 8. Grouping
group_result = penguins.groupby('species')[
    ['body_mass_g', 'flipper_length_mm']
].mean()

print("\nSpecies-wise Average:")
print(group_result)


# 9. Top 10
top_10 = penguins.sort_values(
    by='body_mass_g',
    ascending=False
).head(10)

print("\nTop 10 Heaviest Penguins:")
print(top_10[['species', 'body_mass_g']])


# 10. Scatter plot
plt.figure(figsize=(8, 6))

sns.scatterplot(
    data=penguins,
    x='bill_length_mm',
    y='bill_depth_mm',
    hue='species'
)

plt.title("Bill Length vs Bill Depth")
plt.xlabel("Bill Length (mm)")
plt.ylabel("Bill Depth (mm)")
plt.grid(True)
plt.show()


# 11. Bar chart
avg_mass = penguins.groupby('species')['body_mass_g'].mean()

plt.figure(figsize=(8, 6))

plt.bar(avg_mass.index, avg_mass.values)

plt.title("Average Body Mass by Species")
plt.xlabel("Species")
plt.ylabel("Average Body Mass (g)")
plt.grid(axis='y')
plt.show()


# 12. Histogram
plt.figure(figsize=(8, 6))

plt.hist(penguins['flipper_length_mm'].dropna(),
         bins=15, edgecolor='black')

plt.title("Flipper Length Distribution")
plt.xlabel("Flipper Length (mm)")
plt.ylabel("Frequency")
plt.grid(axis='y')
plt.show()
