import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')

df = sns.load_dataset('iris')

print(df.head())
print()
print(df.shape)
print()
print(df.columns)
print()
print(df.describe())
print()
print(df.isnull().sum())
print()
print(df.info())

df.hist(figsize=(12, 12), layout=(2, 2))
plt.show()

df.plot(kind='box', subplots=True, layout=(2, 2), figsize=(12, 12))
plt.show()

sns.barplot(data=df, x='species', y='petal_length', palette='spring')
plt.title('Average Petal Length of each Species')
plt.show()

print(df['species'].value_counts())

plt.figure(figsize=(10, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='terrain')
plt.title('Correlation Heatmap')
plt.show()

sns.countplot(x='species', palette='BuGn', data=df)
plt.title('Number of Flowers of each Species')
plt.show()

sns.pairplot(df, hue='species')
plt.show()
