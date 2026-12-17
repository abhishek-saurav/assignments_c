import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("penguins")
df = df.dropna()

print(df.head())
print()
print(df.info())

plt.scatter(df["bill_length_mm"], df["body_mass_g"], c="orange", marker="o", edgecolor="black", s=50)
plt.title("Culmen Length vs Body Mass")
plt.xlabel("Culmen Length (mm)")
plt.ylabel("Body Mass (g)")
plt.show()

plt.scatter(df["bill_depth_mm"], df["body_mass_g"], c="purple", marker="^", edgecolor="black", s=50)
plt.title("Culmen Depth vs Body Mass")
plt.xlabel("Culmen Depth (mm)")
plt.ylabel("Body Mass (g)")
plt.show()

sns.pairplot(df, hue="species")
plt.show()

area_df = df.sort_values("bill_length_mm")
plt.fill_between(area_df["bill_length_mm"], area_df["body_mass_g"], color="skyblue", alpha=0.5)
plt.plot(area_df["bill_length_mm"], area_df["body_mass_g"], color="blue")
plt.title("Area Graph - Culmen Length vs Body Mass")
plt.xlabel("Culmen Length (mm)")
plt.ylabel("Body Mass (g)")
plt.show()
