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

# mall_customer dataset:

df = pd.read_csv("unsupervised/Mall_Customers (1).csv")


# select features:
X = df[['Annual Income (k$)', 'Spending Score (1-100)']]


# feature scaling:
scaler = StandardScaler()
X = scaler.fit_transform(X)


# PCA:

"""
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

print(X_pca[:5])

print(pca.explained_variance_ratio_)
print(pca.explained_variance_ratio_.sum())

cum = np.cumsum(pca.explained_variance_ratio_)
k = range(1, len(cum) + 1)

plt.plot(k, cum, marker='o')

plt.axhline(
    0.90,
    color='red',
    linestyle='--',
    label='90% Variance'
)

plt.xlabel('Number of PCA Components')
plt.ylabel('Cumulative Explained Variance')
plt.title('PCA Component Selection')

plt.xticks(k)
plt.legend()
plt.grid()
plt.show()
"""


# pca:
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

print("\nExplained Variance Ratio:")
print(pca.explained_variance_ratio_)

print("\nTotal Variance:")
print(pca.explained_variance_ratio_.sum())


# Elbow Method:

"""
wcss = []

for i in range(1, 11):

    kmeans = KMeans(
        n_clusters=i,
        init='k-means++',
        random_state=42,
        n_init=10
    )

    kmeans.fit(X_pca)

    wcss.append(kmeans.inertia_)


plt.plot(
    range(1, 11),
    wcss,
    marker='o'
)

plt.xlabel('Number of Clusters')
plt.ylabel('WCSS')
plt.title('Elbow Method')
plt.grid()
plt.show()
"""


# model:

model = KMeans(
    n_clusters=4,
    init='k-means++',
    random_state=42,
    n_init=10
)

df['Cluster'] = model.fit_predict(X_pca)


# PCA dataframe:

pca_df = pd.DataFrame(
    data=X_pca,
    columns=['PC1', 'PC2']
)

pca_df['Cluster'] = df['Cluster']


print("\nPCA Data:")
print(pca_df.head())


# display centroid:

centroid = model.cluster_centers_

print("\nCentroid Coordinates:")
print(centroid)


# calculate WCSS:

print("\nWCSS:", model.inertia_)

# Evaluation Metrics:

# graph for PCA:

plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=pca_df,
    x='PC1',
    y='PC2',
    hue='Cluster',
    palette='Set1',
    s=80
)

plt.title("PCA + KMeans Customer Segmentation")
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.legend(title="Customer Cluster")
plt.grid()
plt.show()


# display with centroid:

plt.figure(figsize=(9, 6))

# Customer points:

sns.scatterplot(
    data=pca_df,
    x='PC1',
    y='PC2',
    hue='Cluster',
    palette='Set1',
    s=80
)


# Centroid points:

plt.scatter(
    centroid[:, 0],
    centroid[:, 1],
    color='black',
    marker='X',
    s=250,
    label='Centroid'
)

plt.title("PCA + KMeans with Centroids")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")

plt.legend()
plt.grid()

plt.show()


# Final dataset:

print("\nFinal Dataset:")
print(df.head())

# 
"""
1. select the PCA value automatically. 
2. wine data  ------> DBSCAN +PCA   /

"""
#

sil_score = silhouette_score(pca_df, model.labels_) 
devis_score = davies_bouldin_score(pca_df, model.labels_) 
cal_score = calinski_harabasz_score(pca_df, model.labels_)
print("Silhouette Score: ", sil_score)  # high better 
print("Davies Bouldin Score: ", devis_score)  # low  better
print("Calinski Harabasz Score: ", cal_score) # high better
