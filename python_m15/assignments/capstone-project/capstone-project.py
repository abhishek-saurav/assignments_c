import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')

df = sns.load_dataset("penguins")

print(df.head())
print()
print(df.shape)
print()
print(df.info())

print()
print("Are null values present?")
print(df.isnull().any())
print()
print("Number of null values in each column:")
print(df.isnull().sum())

plt.figure(figsize=(10, 6))
sns.heatmap(df.isnull(), cbar=False, cmap="viridis")
plt.title("Null Values in the Penguins Dataset")
plt.show()

df = df.dropna(how="all")

categorical_columns = ["species", "island", "sex"]
for column in categorical_columns:
    df[column] = df[column].fillna(df[column].mode()[0])

numerical_columns = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
df[numerical_columns] = df[numerical_columns].interpolate()
df[numerical_columns] = df[numerical_columns].bfill().ffill()

print()
print("Null values after cleaning:")
print(df.isnull().sum())

sns.pairplot(df, hue="species")
plt.show()

plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation between Numerical Features")
plt.show()

df[numerical_columns].plot(kind="box", subplots=True, layout=(2, 2), figsize=(10, 8))
plt.show()

print()
print(df["sex"].value_counts())

sns.countplot(x="sex", data=df, palette="husl")
plt.title("Count of Penguins by Gender")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()
