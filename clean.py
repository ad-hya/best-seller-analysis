import pandas as pd 

df = pd.read_csv('bestsellers.csv')

#By setting the inplace parameter to True, the changes are made directly to the original DataFrame.
df.drop_duplicates(inplace=True)

#This code renames the "Name" column to "Title" and the "Year" column to "Publication Year". Again, by setting the inplace parameter to True, the changes are made directly to the original DataFrame.
df.rename(columns={"Name": "Title", "Year": "Publication Year", "User Rating": "Rating"}, inplace=True)
#This code converts the "Price" column to a float data type. Note that we select the "Price" column of the DataFrame using the square bracket notation, and then apply the astype() function to it. The resulting values are then stored back in the "Price" column of the DataFrame.
df["Price"] = df["Price"].astype(float)


