import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    'day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun',
            'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
    'week': ['Week 1', 'Week 1', 'Week 1', 'Week 1', 'Week 1', 'Week 1', 'Week 1',
             'Week 2', 'Week 2', 'Week 2', 'Week 2', 'Week 2', 'Week 2', 'Week 2'],
    'condition': ['Sunny', 'Sunny', 'Cloudy', 'Rainy', 'Rainy', 'Cloudy', 'Sunny',
                  'Cloudy', 'Rainy', 'Rainy', 'Sunny', 'Sunny', 'Cloudy', 'Sunny'],
    'temperature': [31, 32, 29, 25, 24, 28, 33, 28, 24, 23, 30, 32, 27, 31],
    'humidity': [55, 52, 65, 85, 88, 70, 50, 68, 86, 90, 58, 54, 72, 56],
    'rainfall': [0, 0, 2, 18, 22, 4, 0, 3, 20, 25, 0, 0, 5, 1]
}
df = pd.DataFrame(data)
df = df.dropna()

print(df.head())
print(df.info())

sns.barplot(x='day', y='temperature', hue='week', data=df)
plt.title('Temperature per Day by Week')
plt.xlabel('Day')
plt.ylabel('Temperature (C)')
plt.show()

sns.countplot(x='condition', hue='week', data=df)
plt.title('Number of Days for each Weather Condition')
plt.xlabel('Condition')
plt.ylabel('Count')
plt.show()

sns.boxplot(x='condition', y='temperature', data=df)
plt.title('Spread of Temperature by Condition')
plt.xlabel('Condition')
plt.ylabel('Temperature (C)')
plt.show()

sns.stripplot(x='condition', y='humidity', data=df, jitter=True)
plt.title('Humidity by Condition (Strip Plot)')
plt.xlabel('Condition')
plt.ylabel('Humidity (%)')
plt.show()

sns.swarmplot(x='condition', y='rainfall', data=df)
plt.title('Rainfall by Condition (Swarm Plot)')
plt.xlabel('Condition')
plt.ylabel('Rainfall (mm)')
plt.show()

sns.jointplot(x='humidity', y='rainfall', data=df)
plt.suptitle('Humidity vs Rainfall', y=1.02)
plt.show()

sns.pairplot(df[['temperature', 'humidity', 'rainfall']])
plt.suptitle('Pair Plot - Temperature, Humidity and Rainfall', y=1.02)
plt.show()

sns.pointplot(x='day', y='temperature', hue='week', data=df)
plt.title('Temperature Trend through the Week')
plt.xlabel('Day')
plt.ylabel('Temperature (C)')
plt.show()

sns.lmplot(x='humidity', y='temperature', data=df)
plt.title('Humidity vs Temperature - Trend Line')
plt.show()
