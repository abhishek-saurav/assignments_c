import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    'area': ['Indiranagar', 'Koramangala', 'Whitefield', 'Jayanagar', 'HSR Layout',
             'Indiranagar', 'Whitefield', 'Jayanagar', 'Koramangala', 'HSR Layout',
             'Whitefield', 'Jayanagar'],
    'bedrooms': [1, 2, 2, 3, 1, 3, 1, 2, 3, 2, 3, 1],
    'size_sqft': [550, 1000, 1100, 1500, 600, 1600, 650, 1050, 1550, 1050, 1450, 500],
    'rent': [18000, 32000, 26000, 38000, 17000, 52000, 15000, 27000, 48000, 30000, 34000, 14000]
}
df = pd.DataFrame(data)

print("First 5 rows:")
print(df.head())
print()
print(df.info())
print()
print(df.describe())

sns.histplot(data=df, x='rent', bins=6, color='steelblue')
plt.title('Distribution of House Rent')
plt.xlabel('Rent (Rs)')
plt.ylabel('Count')
plt.show()

sns.histplot(data=df, x='size_sqft', kde=True, color='coral')
plt.title('House Size - Histogram with KDE Curve')
plt.xlabel('Size (sqft)')
plt.ylabel('Count')
plt.show()

sns.scatterplot(data=df, x='size_sqft', y='rent', hue='bedrooms')
plt.title('House Size vs Rent')
plt.xlabel('Size (sqft)')
plt.ylabel('Rent (Rs)')
plt.show()

corr = df.corr(numeric_only=True)
print("Correlation table:")
print(corr)
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap - Housing Data')
plt.show()

df['rent_per_sqft'] = df['rent'] / df['size_sqft']
rate = df['rent_per_sqft'].mean()
print()
print('Average rent per sqft:', round(rate, 2))

new_size = 1200
predicted_rent = new_size * rate
print('Predicted rent for a', new_size, 'sqft house:', round(predicted_rent))
