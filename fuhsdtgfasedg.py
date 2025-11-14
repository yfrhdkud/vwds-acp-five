import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv("Penguins Data.csv")
numeric_cols = df.select_dtypes(include="number")

print(df.head(10))
print(df.info())
print(df.isnull().sum())


sns.scatterplot(x="Flipper Length (mm)", y="Body Mass (g)", hue="Species", style="Gender",data=df)
plt.title("Flipper Length vs Body Mass")
plt.show()

sns.pairplot(df, hue="Species")
plt.show()

sns.heatmap(numeric_cols.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap of Penguin Features")
plt.show()