import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors
from sklearn.cluster import KMeans
from sklearn.datasets import make_moons
from  sklearn.neighbors import NearestNeighbors

# 2. Load Dataset
# 3. Select Features
# 4. Visualize Original Data
# 5. Feature Scaling
# 6. Apply DBSCAN
# 7. Count Total Clusters
# 8. Count Customers in Each Cluster
# 9. Visualize DBSCAN Clusters
# 10. Identify Noise Points
# 11. Identify Core Points
# 12. Identify Border Points
# 13. Visualize Core, Border and Noise Points
# Noise Points
# read csv : 

df=pd.read_csv("unsupervised/Mall_Customers (1).csv") 

# select features :
X=df[['Annual Income (k$)','Spending Score (1-100)']] 

# feature scaling :
scaler=StandardScaler()
X=scaler.fit_transform(X)

#k distance  graph : 
"""neighbors = NearestNeighbors(n_neighbors=5)
neighbors_fit = neighbors.fit(X) 

distances, indices = neighbors_fit.kneighbors(X)  

distances =np.sort(distances, axis=0)
plt.figure(figsize=(10,5))
plt.plot(distances[0 :,4])
plt.show()

"""

# apply dbscan  : 

model=DBSCAN(eps=0.4,
             min_samples=5)

labels = model.fit_predict(X)

# count total clusters :
cluster_point = X[labels!=-1]
noise_point = X[labels==-1]

#graph  : 

plt.figure(figsize=(10,10))
plt.scatter(
    cluster_point[:,0],
    cluster_point[:,1],
    c=labels[labels!=-1],
    cmap='viridis',
    s=60,
    label="Clusters",
    alpha=0.5
    
    
)

# noise  point  : 
plt.scatter(
    noise_point[:,0],
    noise_point[:,1],
    c='red',
    s=60,
    label="noise"
)
plt.title("DBSCAN Clusters")
plt.legend()
plt.show()

# count customers in each cluster :
df['Cluster'] =labels
df.groupby('Cluster').size()
print("total  cluster and  there values : ",df.groupby('Cluster').size())

# count noise points :
print("noise  point  are  : ",df[df['Cluster']==-1].shape[0])

# pending  : 
"""
1. how  to decide the  EPS  value  using k distance  graph  . 
2. display  noise  point  ,  border point , core point  in  graph  .  
3. difference  shape using kmeans and  DBSCAN .

"""



