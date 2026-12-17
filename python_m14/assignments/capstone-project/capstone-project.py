import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('IMDB Dataset.csv')

print("First 3 rows:")
print(df.head(3))
print()
print("Last 3 rows:")
print(df.tail(3))

print()
print(df.info())
print()
print(df.describe())

print()
print("Null values in each column:")
print(df.isnull().sum())

print()
print("Average IMDB Rating:", round(np.mean(df['IMDB_Rating']), 2))
print("Average Runtime:", round(np.mean(df['Runtime']), 2))

subset_df = df.loc[41:75]
print()
print("Rows 41 to 75:")
print(subset_df[['Series_Title', 'Released_Year', 'IMDB_Rating', 'Runtime']])
print(subset_df.shape)

most_voted = df[df['No_of_Votes'] == df['No_of_Votes'].max()]
print()
print("Movie with the highest number of votes:")
print(most_voted[['Series_Title', 'Released_Year', 'IMDB_Rating', 'No_of_Votes']])

sns.boxplot(data=df, y='IMDB_Rating', color='skyblue')
plt.title('Box Plot of IMDB Rating')
plt.ylabel('IMDB Rating')
plt.show()

sns.boxplot(data=df, y='Runtime', color='orange')
plt.title('Box Plot of Runtime')
plt.ylabel('Runtime (minutes)')
plt.show()

plt.scatter(df['Runtime'], df['IMDB_Rating'], color='purple')
plt.title('Runtime vs IMDB Rating')
plt.xlabel('Runtime (minutes)')
plt.ylabel('IMDB Rating')
plt.grid(True)
plt.show()

sns.histplot(data=df, x='IMDB_Rating', kde=True, color='steelblue')
plt.title('Distribution of IMDB Rating')
plt.xlabel('IMDB Rating')
plt.ylabel('Count')
plt.show()

sns.histplot(data=df, x='Runtime', kde=True, color='coral')
plt.title('Distribution of Runtime')
plt.xlabel('Runtime (minutes)')
plt.ylabel('Count')
plt.show()

sns.countplot(data=df, x='IMDB_Rating')
plt.title('Number of Movies for each IMDB Rating')
plt.xlabel('IMDB Rating')
plt.ylabel('Number of Movies')
plt.show()
