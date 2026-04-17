import pandas as pd

df = pd.read_csv('dataset.csv')

print(df)
print()
print()
print()

# Selecting a column

print(df['Home'])

print()
print()
print()

# To access all the columns we can use the following code

# print(df[["Home", "Away", "Odds Home" ]])
print()
print()
print()

# Selecting a row/s
print(df.loc[1, ["Home", "Away", "Odds Home"]])
print()
print()

# To select a range of rows we can use the following code
print(df.loc[0:10, ["Home", "Away", "Odds Home"]])
print()
print()
print()

#  filtering data

print(df[df["Odds Home"] > 2.5])

