import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler



df = sns.load_dataset('titanic')

print("Dataset loaded successfully")
print("Original Shape:", df.shape)


print(df.head())


print(df.dtypes)



df = df.drop_duplicates()


df = df.drop([ "class", "who", "adult_male", "deck",
                "embark_town", "alive", "alone"], axis=1)


df["age"] = df["age"].fillna(df["age"].median())
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])

print("\nMissing Values:")
print(df.isnull().sum())



df["sex"].map({"male": 0, "female": 1})

df = pd.get_dummies(df, columns=["embarked"], dtype=int)

print("\nData after Encoding:")
print(df.head())



print(df.describe())



plt.hist(df["age"], bins=20)
plt.xlabel("age")
plt.ylabel("Frequency")
plt.title("age Distribution")
plt.show()



plt.hist(df["fare"], bins=20)
plt.xlabel("fare")
plt.ylabel("Frequency")
plt.title("fare Distribution")
plt.show()


sns.boxplot(x=df["age"])
plt.title("Boxplot of age")
plt.show()


sns.boxplot(x=df["fare"])
plt.title("Boxplot of fare")
plt.show()



X = df.drop("survived", axis=1)
y = df["survived"]


scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)


X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.2,
    random_state=42
)


print("\nFinal Result")
print("Training Data Shape:", X_train.shape)
print("Testing Data Shape :", X_test.shape)

print("\nData preprocessing and EDA completed successfully.")



