import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("penguins")
df = df.dropna()

print(df.head())
print()
print(df.describe())

plt.hist(df["bill_length_mm"], bins=[30, 35, 40, 45, 50, 55, 60], rwidth=0.9, color="orange")
plt.title("Culmen Length of Penguins")
plt.xlabel("Culmen Length (mm)")
plt.ylabel("Number of Penguins")
plt.show()

plt.hist(df["bill_depth_mm"], bins=[13, 14, 15, 16, 17, 18, 19, 20, 21, 22], rwidth=0.9, color="purple")
plt.title("Culmen Depth of Penguins")
plt.xlabel("Culmen Depth (mm)")
plt.ylabel("Number of Penguins")
plt.show()

plt.hist(df["flipper_length_mm"], bins=[170, 180, 190, 200, 210, 220, 230, 240], rwidth=0.9, color="green")
plt.title("Flipper Length of Penguins")
plt.xlabel("Flipper Length (mm)")
plt.ylabel("Number of Penguins")
plt.show()

plt.hist(df["body_mass_g"], bins=[2500, 3000, 3500, 4000, 4500, 5000, 5500, 6000, 6500], rwidth=0.9, color="skyblue")
plt.title("Body Mass of Penguins")
plt.xlabel("Body Mass (g)")
plt.ylabel("Number of Penguins")
plt.show()
