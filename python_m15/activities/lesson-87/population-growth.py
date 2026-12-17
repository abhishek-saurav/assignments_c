import pandas as pd
import matplotlib.pyplot as plt

data = {
    'country': ['Afghanistan', 'Bangladesh', 'Brazil', 'China', 'Germany', 'India', 'Indonesia', 'Japan',
                'Mexico', 'Nigeria', 'Pakistan', 'Philippines', 'Sri Lanka', 'United Kingdom', 'United States',
                'Afghanistan', 'Bangladesh', 'Brazil', 'China', 'Germany', 'India', 'Indonesia', 'Japan',
                'Mexico', 'Nigeria', 'Pakistan', 'Philippines', 'Sri Lanka', 'United Kingdom', 'United States'],
    'year': [1952] * 15 + [2007] * 15,
    'population': [8425333, 46886859, 56602560, 556263527, 69145952, 372000000, 82052000, 86459025,
                   30144317, 33119096, 41346560, 22438691, 7982342, 50430000, 157553000,
                   31889923, 150448339, 190010647, 1318683096, 82400996, 1110396331, 223547000, 127467972,
                   108700891, 135031164, 169270617, 91077287, 20378239, 60776238, 301139947]
}
countries = pd.DataFrame(data)
print(countries.head(3))

c_52 = countries.loc[countries['year'] == 1952]
print(c_52.head())

c_07 = countries.loc[countries['year'] == 2007]
print(c_07.head())

c_merge = c_52.merge(c_07, left_on='country', right_on='country')
c_merge = c_merge.drop(['year_x', 'year_y'], axis=1)
print(c_merge.head())

c_merge['population_growth'] = c_merge['population_y'] - c_merge['population_x']
print(c_merge.head())

c_merge = c_merge.sort_values('population_growth', ascending=False).head(10)
c_merge = c_merge.reset_index()
c_merge = c_merge.drop(['index'], axis=1)
print()
print("Top 10 countries with the biggest population growth:")
print(c_merge)

names = c_merge['country']
pop_grow = c_merge['population_growth'] / 10 ** 6

plt.figure(figsize=(15, 9))
plt.bar(names, pop_grow, width=0.6)
plt.xlabel('Country')
plt.ylabel('Population Growth (Millions)')
plt.title('Top 10 Countries w/the Biggest Population Growth from 1952 to 2007')
plt.xticks(rotation=45)
for x, y in zip(names, pop_grow):
    label = "{:.2f}".format(y)
    plt.annotate(label, (x, y), textcoords="offset points", xytext=(0, 10), ha='center')
plt.show()
