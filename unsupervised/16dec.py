"""
What is hierarchical clustering
Completed
Goal — grouping items using a hierarchy Types — Agglomerative (bottom-up) Distance matrix Dendrogram fundamentals Algorithm workflow (step-by-step): * Compute distance matrix * Treat each point as a single cluster * Merge closest clusters * Recompute distances * Repeat until one cluster remains Linkage methods (Agglomerative): * Single * Complete * Average * Ward Distance metrics — Euclidean, Manhattan (overview)
Types - Divisive (top-down)
Completed
How divisive differs from agglomerative When divisive is preferred Dendrogram interpretation (deep dive) Cluster selection using dendrogram * Cutting dendrogram * Height threshold Choosing optimal number of clusters Comparing linkage effects visually Hands-on (light): Plot dendrogram Cut dendrogram to form clusters

"""
"""
step :1 load wine dataset
step :2 convert dataset into dataframe 
step :3 select important features 
step :4 dendrogram 
step :5 Feature scaling 
step :6 Visualize the dendrogram (Scaled data) 
step :7 Apply Agglomerative Clustering
step :8 ground truth and  prediction 
step :9 Confusion Matrix 
step :10 ARI ,FMS 

"""

import  pandas  as pd 
from sklearn.preprocessing import StandardScaler
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import confusion_matrix, accuracy_score, f1_score, adjusted_rand_score
import matplotlib.pyplot as plt
from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score
)
import seaborn as sns


df =pd.read_csv("unsupervised/Mall_Customers (1).csv")

X=df[['Annual Income (k$)', 'Spending Score (1-100)']]
print(X.head()) 

# scatter plot  : 

plt.figure(figsize=(10,10))
plt.scatter(X['Annual Income (k$)'],
            X['Spending Score (1-100)'])
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.show() 

# graph  : dendogram  before  scaling :

plt.figure(figsize=(10,10))
plt.title("Dendrogram Before Scaling")
dendrogram(linkage(X, method='ward'))
plt.xlabel("Customers")
plt.ylabel("Euclidean Distance")
plt.show() 

# scale : 
scaler = StandardScaler()
X_scale = scaler.fit_transform(X)

# graph : dendogram  after  scaling :
plt.figure(figsize=(10,10))
plt.title("Dendrogram Before Scaling")
dendrogram(linkage(X_scale, method='ward'))
plt.xlabel("Customers")
plt.ylabel("Euclidean Distance")
plt.show()  

# apply AgglomerativeClustering : 

model = AgglomerativeClustering(n_clusters=4, 
                                metric='euclidean', 
                                linkage='ward')

labels = model.fit_predict(X_scale)
df['Cluster'] = labels
print(df.head())

# graph  for cluster  : 
plt.figure(figsize=(10,10))
plt.scatter(X['Annual Income (k$)'],
            X['Spending Score (1-100)'],
            c=labels)
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.show()

# confusion  matrix : 

cm =confusion_matrix(labels, df['Cluster'])
print(cm)

# graph  : 

sns.heatmap(cm, 
            annot=True,
            fmt='d')
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

print(df['Cluster'].value_counts())
