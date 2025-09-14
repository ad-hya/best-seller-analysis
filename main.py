import pandas as pd

df = pd.read_csv('bestsellers.csv')

#top five 
print(df.head())

#get the shape of the spreadsheet
print(df.shape)

#get the column names of the spreadsheet 
print(df.columns)

#get summary stats for each column 
print(df.describe())


