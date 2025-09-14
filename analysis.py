import pandas as pd 
df = pd.read_csv('bestsellers.csv')

author_counts = df['Author'].value_counts()
print(author_counts)

avg_rating_by_genre = df.groupby("Genre")["User Rating"].mean()
print(avg_rating_by_genre)

