import pandas as pd

data = {
    "Name": ["Aarav", "Priya", "Rohan", "Sneha", "Vikram"],
    "Python": [88, 92, 79, 95, 84],
    "Java": [82, 89, 85, 91, 78],
    "DBMS": [90, 94, 81, 88, 86],
}

df = pd.DataFrame(data)
print(df)

#rename a col
df.rename(columns={"Java":"NT"}, inplace=True)
print(df)