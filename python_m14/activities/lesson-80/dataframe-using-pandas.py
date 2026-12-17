import pandas as pd

print('--- Pandas Series ---')
hours = [6, 4, 3, 5]
hobby_hours = pd.Series(hours, index=['Chess', 'Photography', 'Guitar', 'Coding'])
print(hobby_hours)

print()
print('--- Pandas DataFrame ---')
data = {
    'Name': ['Abhishek', 'Rohan', 'Meera', 'Kabir', 'Anaya'],
    'Age': [31, 29, 30, 32, 28],
    'School': ['St. Alberts', 'St. Alberts', 'St. Marys', 'St. Johns', 'St. Alberts'],
    'Hobby': ['Chess', 'Guitar', 'Photography', 'Coding', 'Chess'],
    'Score': [92, 85, 88, 79, 90]
}
df = pd.DataFrame(data)
print(df)

print()
print('Row 0:')
print(df.loc[0])

print()
print('Rows 1 to 3:')
print(df.loc[1:3])

print()
print('First 3 rows:')
print(df.head(3))

print()
print('Last 2 rows:')
print(df.tail(2))

print()
print('DataFrame info:')
print(df.info())

print()
print('--- Save and read the DataFrame as a CSV ---')
df.to_csv('friends.csv', index=False)
friends_df = pd.read_csv('friends.csv')
print(friends_df)
