import pandas as pd

data = [100, 200, 300]

# Creating a Series with custom index
series = pd.Series(data, [1, 2, 3])

# Here we are using the loc method to access the value at index 1, which will return 100.
print(series.loc[1])
print()
print()
print()

# To access a value by its position, we can use the iloc method. For example, series.iloc[0] will return 100, as it is the value at the first position (index 0) in the Series.
print(series.iloc[0])
print()
print()
print()

# This will return a Series containing only the values that are greater than 150, which in this case will be 200 and 300.
print(series[series > 150])
print()
print()
print()

# Moving to dictionaries
data_dict = {'a': 100, 'b': 200, 'c': 300}

# Creating a Series from a dictionary
series_from_dict = pd.Series(data_dict)
print(series_from_dict.loc['a'])
