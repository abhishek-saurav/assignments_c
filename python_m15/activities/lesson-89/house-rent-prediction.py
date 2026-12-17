import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    'area': ['Indiranagar', 'Koramangala', 'Whitefield', 'Jayanagar', 'HSR Layout', 'Indiranagar',
             'Whitefield', 'Jayanagar', 'Koramangala', 'HSR Layout', 'Whitefield', 'Jayanagar'],
    'bedrooms': [1, 2, 2, 3, 1, 3, 1, 2, 3, 2, 3, 1],
    'size_sqft': [550, 1000, 1100, 1500, 600, 1600, 650, 1050, 1550, 1050, 1450, 500],
    'house_age': [12, 8, 3, 15, 6, 10, 2, 18, 5, 7, 4, 20],
    'rent': [18000, 32000, 26000, 38000, 17000, 52000, 15000, 27000, 48000, 30000, 34000, 14000]
}
HouseDF = pd.DataFrame(data)

print(HouseDF.head())
print()
print(HouseDF.info())
print()
print(HouseDF.describe())
print()
print(HouseDF.columns)

plt.scatter(HouseDF['size_sqft'], HouseDF['rent'], c="blue")
plt.title("House Size vs Rent")
plt.xlabel("Size (sqft)")
plt.ylabel("Rent (Rs)")
plt.show()

sns.pairplot(HouseDF)
plt.show()

numeric_df = HouseDF.select_dtypes(include=[np.number])
plt.figure(figsize=(8, 6))
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', linewidths=0.5)
plt.title("Correlation Heatmap")
plt.show()
