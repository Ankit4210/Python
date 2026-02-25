import pandas as pd
a=pd.read_csv('data.csv')
print(a)
print('First 5 rows: ')
print(a.head())
print('Data types: ')
print(a.dtypes)
print('Missing values per columns: ')
print(a.isnull().sum())
a_cleaned = a.drop_duplicates()
print("Shape after removing dulpicates: ")
print(a_cleaned.shape)

