
import pandas as pd

from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


data = load_digits()
X = pd.DataFrame( data.data , columns=data.feature_names)
y = data.target


X_train , X_test, y_train ,y_test = train_test_split( X ,y , random_state=42 ,test_size=0.2)


# Before Pca
m1 = RandomForestClassifier(random_state=42)
m1.fit(X_train , y_train)
rf_predict = m1.predict(X_test)

print("Accuracy of RF - before PCA : " , accuracy_score(y_test , rf_predict))



#-------


pca = PCA( n_components=10 )

X_train_pca = pca.fit_transform(X_train)
X_test_pca = pca.transform(X_test)

print( X_train_pca , X_test_pca )



m2 = RandomForestClassifier( random_state=42 )
m2.fit( X_train_pca , y_train )
rf_predict_pca = m2.predict( X_test_pca )


print("Accuracy of RF - after PCA : " , accuracy_score(y_test , rf_predict_pca))
