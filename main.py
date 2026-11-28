import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns 
from sklearn.cluster import KMeans 
from sklearn.preprocessing import StandardScaler

dataframe= pd.read_csv("D:\\customer_segmentation\\Mall_Customers.csv")

# print(dataframe.head())
# print(dataframe.shape)
# print(dataframe.describe())
# print(dataframe.info())
# print(dataframe.isnull().sum())
# print(dataframe.isnull().sum().sum())

dataframe["Gender"]= dataframe["Gender"].map({"Male":0, "Female":1})

# scaler= StandardScaler()

x= dataframe.drop(["CustomerID"], axis= 1)
# print(x.shape)
# print(x.dtypes)

x_analyse= x.iloc[:,[2,3]].values
# print(x_analyse)

# x_scaled= scaler.fit_transform(x)
# print(x_scaled.shape)
# print(x_scaled.head[:5])

# wcss= []

# for i in range(1, 11):
#     kmeans= KMeans(n_clusters= i, random_state=2)
#     kmeans.fit(x_analyse)

#     wcss.append(kmeans.inertia_)

# sns.set_theme()
# plt.plot(range(0, 10), wcss)
# plt.title("Elbow Graph")
# plt.xlabel("Number of Clusters")
# plt.ylabel("WCSS")
# plt.show()

kmeans= KMeans(n_clusters=4, init="k-means++", random_state=2)
y= kmeans.fit_predict(x_analyse)
# print(y)

# kmeans= KMeans(n_clusters=5, init="k-means++", random_state=2)
# y= kmeans.fit_predict(x_scaled)
# print(y)


plt.figure(figsize=(8,8))
plt.scatter(x_analyse[y==0,0], x_analyse[y==0,1], s=25, c="green", label="Cluster_1")
plt.scatter(x_analyse[y==1,0], x_analyse[y==1,1], s=25, c="red", label="Cluster_2")
plt.scatter(x_analyse[y==2,0], x_analyse[y==2,1], s=25, c="orange", label="Cluster_3")
plt.scatter(x_analyse[y==3,0], x_analyse[y==3,1], s=25, c="blue", label="Cluster_4")
plt.scatter(x_analyse[y==4,0], x_analyse[y==4,1], s=25, c="yellow", label="Cluster_5")

plt.scatter(kmeans.cluster_centers_[:,0], kmeans.cluster_centers_[:,1], c="cyan", s=50, label="Centroids")
plt.title("Customer Segmentation")
plt.xlabel("Spending_Score(1-100)")
plt.ylabel("Annual_Income(k$)")
plt.show()