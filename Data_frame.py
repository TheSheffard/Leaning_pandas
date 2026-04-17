import pandas as pd

# Data frame is a 2D data structure in pandas, which is similar to a table in a relational database or an Excel spreadsheet. It consists of rows and columns, where each column can have a different data type (e.g., integer, float, string). DataFrames are widely used for data manipulation and analysis in Python.

data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
}

# Creating a DataFrame from a dictionary
# By default, the index will be assigned as 0, 1, 2, ... but you can also specify a custom index if needed.

data_frame = pd.DataFrame(data, index=["Employee1", "Employee2", "Employee3"])

print(data_frame)
print()
print()
print()

# Accessing columns, you select it by the column name, which will return a Series object containing the data for that column. You can also access multiple columns by passing a list of column names.
print(data_frame["Name"])
print()
print()
print()

# Accessing rows, you can use the .loc[] accessor to access rows by their index labels. For example, to access the row for "Employee1", you can do:
print(data_frame.loc["Employee1"])
print()
print()
print()

# Note that you can also select by integer position using .iloc[] if you prefer to access rows by their integer index (0-based). For example, to access the first row, you can do:
print(data_frame.iloc[0])

# TO add a new column to the DataFrame, you can simply assign a new list or Series to a new column name. For example, to add a "City" column:

data_frame["position"] = ["cook", "waiter", "manager"]

print(data_frame)
print()
print()
print()

# How to add a new row/ rows to the DataFrame 
new_row = pd.DataFrame(
    [{"Name": "david", "Age": 40, "position": "cleaner"}, 
    {"Name": "eve", "Age": 20, "position": "security"}
    ], index=["Employee4", "Employee5"])

data_frame = pd.concat([data_frame, new_row])
print(data_frame)

