
import pandas as pd

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier

from sklearn.metrics import accuracy_score , precision_score , recall_score , f1_score , confusion_matrix



data = load_breast_cancer()


X = pd.DataFrame( data.data , columns=data.feature_names)
y = data.target 


X_train , X_test , y_train , y_test = train_test_split( X,y ,test_size=0.2 , random_state=42)


m1 = make_pipeline( StandardScaler(),
                    LogisticRegression()
                    )

m2 = make_pipeline( StandardScaler(),
                    KNeighborsClassifier(n_neighbors=3)
                    )

m1.fit(X_train , y_train)
m2.fit(X_train , y_train)

log_predict = m1.predict(X_test)
knn_predict = m2.predict(X_test)


acc_lg = accuracy_score(y_test , log_predict)
acc_kn = accuracy_score(y_test , knn_predict)

prc_lg = precision_score(y_test, log_predict)
prc_kn = precision_score(y_test , knn_predict)

recall_lg = recall_score(y_test, log_predict)
recall_kn = recall_score(y_test , knn_predict)

f1_lg = f1_score(y_test, log_predict)
f1_kn = f1_score(y_test , knn_predict)

print(
    "LogR :" , f"{acc_lg} , {prc_lg} , {recall_lg} , {f1_lg}"
) 
print(
    "KNN :" , f"{acc_kn} , {prc_kn} , {recall_kn} , {f1_kn}"
)

cofm_m1 = confusion_matrix(y_test , log_predict)
cofm_m2 = confusion_matrix(y_test , knn_predict)

print(cofm_m1)
print(cofm_m2)