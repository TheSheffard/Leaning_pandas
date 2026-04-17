import pandas as pd

# Aggregate function are used to perform a calculation on a set of values and return a single value.
# Common aggregate functions include sum, mean, count, min, max, etc.

df = pd.read_csv('dataset.csv')


print(df)
print(df.mean(numeric_only=True))  # Calculate the mean of each column
print()
print()
print()
print(df.sum(numeric_only=True))   # Calculate the sum of each column
print()
print()
print()

print(df.min(numeric_only=True))   # Calculate the minimum value of each column
print()
print()
print()

print(df.max(numeric_only=True))   # Calculate the maximum value of each column
print()
print()
print()

print(df.count())  # Count the number of non-null values in each column


group  = df.groupby('Total Odds') 