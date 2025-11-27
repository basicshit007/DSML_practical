import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df=pd.read_csv('./Titanic.csv')
print(df.head())
print('\n\n')

plt.figure(figsize=(8,6))
sns.countplot(data=df, x='Sex', hue='Survived')
plt.title("Survival Count by Gender")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(data=df, x='Pclass', hue='Survived')
plt.title("Survival Count based on Class")
plt.show()

plt.figure(figsize=(8,6))
sns.histplot(data=df,x='Age')
plt.title("Age Distribution of Passengers")
plt.show()

plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()


