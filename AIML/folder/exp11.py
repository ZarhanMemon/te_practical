

import pandas as pd


from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split , cross_val_score , GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier ,  AdaBoostClassifier
from sklearn.metrics import accuracy_score



data = load_breast_cancer()
X = pd.DataFrame( data.data , columns=data.feature_names)
y = data.target



scaler = StandardScaler()
X = scaler.fit_transform(X)


X_train , X_test , y_train ,y_test = train_test_split( 
                                        X, y , random_state = 42 , test_size=0.2
                                        )



models = [ SVC() , RandomForestClassifier()  ,AdaBoostClassifier() ]


for m in models:
    print(" \n " , m )
    print("-> Cross Validation :" , cross_val_score( m , X_train , y_train , cv=5 ).mean() )
    
    m.fit( X_train , y_train )
    
    prediction = m.predict(X_test)
    print("-> Accuracy : " ,  accuracy_score(y_test , prediction ) )
    
    
    
# Grid-Search

svm = SVC()

grid = GridSearchCV(
    SVC() ,
    { 'C' : [0.1 , 1 ,10] , 'kernel': ['linear' , 'rbf']} ,   # params we give
    cv = 5
)


svm.fit( X_train , y_train )
grid.fit( X_train , y_train )


svm_prd = svm.predict(X_test)
grid_prd = grid.predict(X_test)


print("\n Best Parameters :" , grid.best_params_ )                      # show the best params to use
print("Before Grid - SVMC :" , accuracy_score( y_test , svm_prd ) )
print("After Grid - SVMC : " , accuracy_score( y_test , grid_prd ))
