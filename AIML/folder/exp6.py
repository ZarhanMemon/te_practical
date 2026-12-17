
import pandas as pd 

from sklearn.datasets import fetch_california_housing
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler , PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

from sklearn.metrics import  r2_score ,mean_absolute_error , mean_squared_error



data = fetch_california_housing()

print(data)

X = pd.DataFrame( data.data , columns=data.feature_names )
y = data.target


X_train, X_test, y_train, y_test = train_test_split( X , y ,test_size=0.2, random_state=42 )



m1 = make_pipeline( 
        StandardScaler(),
        LinearRegression()
        )

m2 = make_pipeline(
        StandardScaler(),
        PolynomialFeatures(degree= 2),
        LinearRegression()
)


m1.fit(X_train , y_train)
m2.fit(X_train , y_train)


linear_p = m1.predict(X_test)
poly_p = m2.predict(X_test)


r2_l = r2_score(y_test , linear_p)
r2_p = r2_score(y_test , poly_p)

mae_l = mean_squared_error(y_test , linear_p)
mae_p = mean_absolute_error(y_test , poly_p)

mse_l = mean_squared_error(y_test , linear_p)
mse_p  = mean_squared_error(y_test , poly_p)



print(
    "Linear" , f"{r2_l} , {mae_l} , {mse_l}"
) 
print(
    "Poly" , f"{r2_p} , {mae_p} , {mse_p}"
)