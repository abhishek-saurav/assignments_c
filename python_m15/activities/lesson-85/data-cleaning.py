import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = {
    'country': ['India', 'India', 'India', np.nan, 'India', 'India',
                'Brazil', 'Brazil', 'Brazil', 'Brazil', 'Brazil', 'Brazil'],
    'date': ['2021-03-01', '2021-03-02', '2021-03-03', np.nan, '2021-03-05', '2021-03-06',
             '2021-03-01', '2021-03-02', '2021-03-03', '2021-03-04', '2021-03-05', '2021-03-06'],
    'total_vaccinations': [14300000, np.nan, 16600000, np.nan, 18900000, 20000000,
                           6900000, 7400000, np.nan, 8500000, 9100000, np.nan],
    'people_vaccinated': [11200000, 11900000, np.nan, np.nan, 14100000, 14800000,
                          5300000, np.nan, 6100000, 6500000, np.nan, 7300000],
    'daily_vaccinations': [np.nan, 1100000, 1150000, np.nan, 1170000, 1100000,
                           np.nan, 500000, 520000, 560000, 600000, 610000]
}
df = pd.DataFrame(data)

print("First 10 rows:")
print(df.head(10))

print()
print("Columns with null values:")
print(df.isnull().any())

print()
print("Number of null values in each column:")
print(df.isnull().sum())

plt.figure(figsize=(10, 6))
sns.heatmap(df.isnull(), cbar=False, cmap="viridis")
plt.title("Missing Values in the Vaccination Data")
plt.show()

df = df.dropna(how="all")
print()
print("After dropna(how='all'):")
print(df)

df = df.bfill()
print()
print("After bfill():")
print(df)

numerical_columns = ['total_vaccinations', 'people_vaccinated', 'daily_vaccinations']
df[numerical_columns] = df[numerical_columns].interpolate()

df_dropped = df.dropna()
print()
print("Cleaned Data:")
print(df_dropped)

print()
print("Null values after cleaning:")
print(df_dropped.isnull().sum())
