

import pandas as pd 


from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB

from sklearn.metrics import accuracy_score , precision_score , recall_score , f1_score , confusion_matrix



data = load_breast_cancer()

X = pd.DataFrame(data.data , columns=data.feature_names)
y = data.target


X_train ,X_test , y_train , y_test = train_test_split( X ,y , random_state=42 , test_size=0.2)


m1 = make_pipeline( StandardScaler(),
                    DecisionTreeClassifier(random_state=42)
                    )

m2 = make_pipeline( StandardScaler(),
                    GaussianNB()
                    )

m1.fit(X_train , y_train)
m2.fit(X_train , y_train)


dt_predict = m1.predict(X_test)
gnb_predict = m2.predict(X_test)



acc_dt = accuracy_score(y_test , dt_predict)
acc_gnb = accuracy_score(y_test , gnb_predict)

prc_dt = precision_score(y_test, dt_predict)
prc_gnb = precision_score(y_test , gnb_predict)

recall_dt = recall_score(y_test, dt_predict)
recall_gnb = recall_score(y_test , gnb_predict)

f1_dt = f1_score(y_test, dt_predict)
f1_gnb = f1_score(y_test , gnb_predict)

print(
    "LogR :" , f"{acc_dt} , {prc_dt} , {recall_dt} , {f1_dt}"
) 
print(
    "gnbN :" , f"{acc_gnb} , {prc_gnb} , {recall_gnb} , {f1_gnb}"
)

cofm_m1 = confusion_matrix(y_test , dt_predict)
cofm_m2 = confusion_matrix(y_test , gnb_predict)

print(cofm_m1)
print(cofm_m2)
