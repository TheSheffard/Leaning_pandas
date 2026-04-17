import pandas as pd

# Read CSV file
df = pd.read_csv('dataset.csv')

# To drop a column, use the drop() method

df = df.drop(columns=["Results", "Home"])
print(df)
print()
print()
print()


# Handling missing values
# we can drop any rows with missing values using the dropna() method
df = df.dropna() # any column with missing values will be dropped
print(df)
print()
print()
print()

# Another way to handle missing values is to fill them with a specific value using the fillna() method
df = df.fillna(0) # fill missing values with 0
print(df)

# To remove duplicate rows, we can use the drop_duplicates() method
df = df.drop_duplicates()
print(df)