import pandas as pd
import ast
from sklearn.feature_extraction.text import TfidfVectorizer
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.cluster import KMeans
from sklearn.decomposition import TruncatedSVD
import numpy as np
import time

from sklearn.metrics import calinski_harabasz_score
'''Clusters books based on titles'''
debug = 1

def join_lemmas(lemma_str):
    try:
        lemma_arr = ast.literal_eval(lemma_str)
        joined_lemma = " ".join(lemma_arr)
        return joined_lemma
    except Exception as e:
        print(f"Error processing lemma_str: {lemma_str}, Error: {e}")
        return None  # or handle the error in an appropriate way


def cluster_lengths(cluster_labels):
    cluster_lengths = {}
    for label in cluster_labels:
        if label in cluster_lengths:
            cluster_lengths[label] += 1
        else:
            cluster_lengths[label] = 1
    return cluster_lengths

#reading cleaned data
book_Data = pd.read_csv('../Cleaned Data/Clean-BX-Books-Valid.2.csv')
lemmas = book_Data['Book-Title-Lemmas']
lemmas = lemmas.apply(join_lemmas)
print(len(lemmas))
#if debug != 0: print("Lemmas after joining:", lemmas[:5])  # Debug

#if debug != 0: print(lemmas.head(10))

#TFIDF vectorisation
vectoriser = TfidfVectorizer()
tfIdfVector = vectoriser.fit_transform(lemmas)
tfidf_array = tfIdfVector.toarray()
vector_names = vectoriser.get_feature_names_out()

#n_components_list = [2, 3, 5, 50,100, 250, 500, 1000, 4000]
n_components_list = [4000]
pca_tfidf_vector = []
variance_ratios = []
for n_components in n_components_list:
    svd = TruncatedSVD(n_components=n_components)
    if debug != 0: start_time = time.time()
    transformed_vector = svd.fit_transform(tfIdfVector)
    variance_ratios.append(np.sum(svd.explained_variance_ratio_))
    pca_tfidf_vector.append(transformed_vector)
    print("Number of components:", n_components)
    print("Proportion of variance captured:", np.sum(svd.explained_variance_ratio_))
    if debug != 0:
        end_time = time.time()
        execution_time = end_time - start_time
        print("Execution time:", execution_time, "seconds")


'''plt.figure(figsize=(10, 6))
plt.plot(n_components_list, variance_ratios, marker='o')
plt.title('Proportion of Variance Captured by Number of Components')
plt.xlabel('Number of Components')
plt.ylabel('Proportion of Variance Captured')
plt.grid(True)
#plt.show()'''

#Kmeans clustering

n_components_i = 0
#elbow_K_range = range(600, 1001, 100)
#distortions = []
kmeans = KMeans(n_clusters=500, init='k-means++')
kmeans.fit(pca_tfidf_vector[n_components_i])
cluster_labels = kmeans.labels_
print(len(cluster_labels))
for i, label in enumerate(cluster_labels):
    print(f"{lemmas[i]} is in cluster {label}")
    if i >= 5:
        break

lengths = cluster_lengths(cluster_labels)
print("Cluster Lengths:", lengths)

cluster_df_title = pd.DataFrame({'Book-Title': book_Data['Book-Title'], 'Cluster': cluster_labels})
cluster_df_ISBN = pd.DataFrame({'ISBN': book_Data['ISBN'], 'Cluster': cluster_labels})

# Create a dictionary to store data points for each cluster
cluster_data_title = {}
cluster_data_ISBN = {}
for cluster in cluster_df_title['Cluster'].unique():
    cluster_data_title[cluster] = cluster_df_title[cluster_df_title['Cluster'] == cluster]['Book-Title'].tolist()
    cluster_data_ISBN[cluster] = cluster_df_ISBN[cluster_df_ISBN['Cluster'] == cluster]['ISBN'].tolist()

# Find the length of the longest list of titles
max_length = max(len(titles) for titles in cluster_data_title.values())
max_length = max(len(ISBN) for ISBN in cluster_data_ISBN.values())

# Extend lists shorter than the longest list with None values
for cluster, titles in cluster_data_title.items():
    if len(titles) < max_length:
        cluster_data_title[cluster].extend([None] * (max_length - len(titles)))


for cluster, ISBN in cluster_data_ISBN.items():
    if len(ISBN) < max_length:
        cluster_data_ISBN[cluster].extend([None] * (max_length - len(ISBN)))


# Convert the dictionary to a DataFrame
cluster_df_title = pd.DataFrame(cluster_data_title)
cluster_df_ISBN = pd.DataFrame(cluster_data_ISBN)

# Write the DataFrame to a CSV file
cluster_df_title.to_csv('TITLE CLUSTERING/clustered_data.csv', index=False)
cluster_df_ISBN.to_csv('TITLE CLUSTERING/clustered_dataISBN.csv', index=False)



'''for i in elbow_K_range:
    if debug != 0: start_time = time.time()
    kmeans = KMeans(n_clusters=i, init='k-means++')
    kmeans.fit(pca_tfidf_vector[n_components_i])
    ch_score = calinski_harabasz_score(tfIdfVector.toarray(), kmeans.labels_)  # X is your data
    distortions.append(ch_score)
    if debug != 0:
        end_time = time.time()
        execution_time = end_time - start_time
        print(i, "clusters\nExecution time:", execution_time, "seconds")
plt.figure()
plt.plot(elbow_K_range, distortions, 'bx-')

plt.title('The Elbow Method showing the optimal k')
plt.xlabel('k')
plt.ylabel('Distortion')'''