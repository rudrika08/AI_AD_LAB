import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.impute import SimpleImputer

df = sns.load_dataset("iris")
print("\nOriginal Dataset:\n", df.head())

df.loc[5:7, "sepal_length"] = np.nan
df.loc[10, "species"] = np.nan

print("\nDataset with Missing Values Introduced:\n", df.head(12))

num_imputer = SimpleImputer(strategy="mean")
df["sepal_length"] = num_imputer.fit_transform(df[["sepal_length"]])

cat_imputer = SimpleImputer(strategy="most_frequent")
df["species"] = cat_imputer.fit_transform(df[["species"]]).ravel()

print("\nDataset After Handling Missing Values:\n", df.head(12))

label = LabelEncoder()
df["species_encoded"] = label.fit_transform(df["species"])

print("\nDataset After Encoding:\n", df.head())

scaler = StandardScaler()

df_scaled = df.copy()
df_scaled[["sepal_length", "sepal_width", "petal_length", "petal_width"]] = scaler.fit_transform(
    df[["sepal_length", "sepal_width", "petal_length", "petal_width"]]
)

print("\nScaled Dataset:\n", df_scaled.head())

plt.figure(figsize=(6,4))
plt.hist(df["sepal_length"], bins=20)
plt.title("Distribution of Sepal Length")
plt.xlabel("Sepal Length")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(6,4))
sns.scatterplot(data=df, x="sepal_length", y="petal_length", hue="species")
plt.title("Sepal Length vs Petal Length")
plt.show()

plt.figure(figsize=(8,6))
numeric_corr = df_scaled.select_dtypes(include=[np.number]).corr()
sns.heatmap(numeric_corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()