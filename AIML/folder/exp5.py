import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


df = sns.load_dataset('titanic')

print( df.head)
print(df.describe)

df = df[['age', 'fare', 'sex' , 'survived']]

df['age'] = df['age'].fillna(df['age'].median())

df = pd.get_dummies(df, columns=['sex'] , drop_first=True , dtype=int)

df.hist()
plt.show()

print(df.head)
sns.countplot( data= df , x = 'sex_male' )
plt.show()

sns.boxplot( df, x='fare' , y='survived')
plt.show()

sns.heatmap(df.corr(numeric_only=True) , cmap='coolwarm' ,annot=True )
plt.show()

X = df.drop('survived' , axis=True)
y = df['survived']


X_train, X_test, y_train, y_test = train_test_split( X , y , test_size=0.2 , random_state=42)


scaler = StandardScaler()
X_scale_train = scaler.fit_transform(X_train)
X_scale_test = scaler.transform(X_test)


print("done")