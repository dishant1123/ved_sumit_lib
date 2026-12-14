import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score
)
# mall_customer  dataset : 


df=pd.read_csv("unsupervised/Mall_Customers (1).csv") 

# select features :
X=df[['Annual Income (k$)','Spending Score (1-100)']] 

# feature scaling :
scaler=StandardScaler()
X=scaler.fit_transform(X)

# PCA : 
pca=PCA(n_components=2)
X_pca=pca.fit_transform(X)
print(X_pca[:5])

print(pca.explained_variance_ratio_)
print(pca.explained_variance_ratio_.sum()) 

# k-means clustering  :


# before  vs  after pca  
