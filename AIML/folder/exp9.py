import matplotlib.pyplot as plt
import pandas as pd

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from sklearn.cluster import KMeans , AgglomerativeClustering
from scipy.cluster.hierarchy import dendrogram , linkage 



data = load_iris()
X = pd.DataFrame(data.data , columns=data.feature_names)
y = data.target


X_train,X_test,y_train,y_test = train_test_split(
                            X,y,random_state=42,test_size=0.2
                            )


# Elbow method
sse = [ ]

for k in range(1,11):
    m = make_pipeline( StandardScaler(),
                        KMeans( n_clusters=k , random_state=42)
                )
    m.fit(X_train , y_train)
    sse.append(m[1].inertia_)
    

plt.plot( range(1,11) , sse , marker='o')
plt.title("Elbow method")
plt.show()
# Elbow point = 5 = n_cluster


d = linkage(X_train , method="ward")
dendrogram(d)
plt.title('Dendrogram')
plt.show()




m1 = make_pipeline( StandardScaler(),
                   KMeans( n_clusters=3 , random_state=42 , n_init=10)
                )

m2 = make_pipeline( StandardScaler(),
                    AgglomerativeClustering(n_clusters=3))



kmean_predict = m1.fit_predict(X_test)
agg_predict = m2.fit_predict(X_test)


results_df = X_test.copy()
results_df['KMeans_Cluster'] = kmean_predict
results_df['Agg_Cluster'] = agg_predict

print(results_df.head(10))