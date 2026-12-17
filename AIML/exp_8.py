

import pandas as pd


from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB

from sklearn.metrics import accuracy_score ,precision_score ,f1_score,recall_score,confusion_matrix



data = load_breast_cancer()

X = pd.DataFrame( data.data , columns=data.feature_names) 
y = data.target



X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)



m1 = make_pipeline( StandardScaler(),
                    DecisionTreeClassifier( random_state=42 )
                    )

m2 = make_pipeline( StandardScaler(),
                    GaussianNB()
                    )



m1.fit(X_train , y_train)
m2.fit(X_train , y_train)


dt_predict = m1.predict(X_test)
gb_predict = m2.predict(X_test)



accuracy_dt = accuracy_score(y_test, dt_predict)
precision_dt = precision_score(y_test, dt_predict , average="weighted")
recall_dt = recall_score(y_test, dt_predict ,  average="weighted")
f1_dt = f1_score(y_test, dt_predict,  average="weighted")

print("\n DecisionTree Results")
print("Accuracy :", accuracy_dt)
print("Precision:", precision_dt)
print("Recall   :", recall_dt)
print("F1 Score :", f1_dt)


cm_dt = confusion_matrix(y_test, dt_predict)

print("\n Decisiontree Confusion Matrix:")
print(cm_dt)





accuracy_gb = accuracy_score(y_test, gb_predict)
precision_gb = precision_score(y_test, gb_predict , average="weighted")
recall_gb = recall_score(y_test, gb_predict,  average="weighted")
f1_gb = f1_score(y_test, gb_predict ,  average="weighted")

print("\n GNB Results")
print("Accuracy :", accuracy_gb)
print("Precision:", precision_gb)
print("Recall   :", recall_gb)
print("F1 Score :", f1_gb)


cm_gb = confusion_matrix(y_test, gb_predict)

print("\n GNB  Confusion Matrix:")
print(cm_gb)




results = pd.DataFrame({
    "Model": [
        "Decision Tree",
        "GausionNaive bayes"
    ],
    "Accuracy": [
        accuracy_dt,
        accuracy_gb
    ],
    "Precision": [
        precision_dt,
        precision_gb
    ],
    "Recall": [
        recall_dt,
        recall_gb
    ],
    "F1 Score": [
        f1_dt,
        f1_gb
    ]
})

print("\nComparison of Results:")
print(results)

