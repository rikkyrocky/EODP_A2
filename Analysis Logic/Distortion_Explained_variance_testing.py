import pandas as pd
import ast
import os
from sklearn.feature_extraction.text import TfidfVectorizer
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.cluster import KMeans
from sklearn.decomposition import TruncatedSVD
import numpy as np
import time
output_dir = "../EV_Distortion_Graphs"

from sklearn.metrics import calinski_harabasz_score

'''Performs PCA at various levels of components and k means clustering at various
 levels of clusters and outputs graphs for distortion and explained variance against the above independent variables'''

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

# Define the directory to save the images and CSV files
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Define the range of principal components
n_components_list = [4000]

# Define the range of clusters
cluster_range = range(100, 1001, 50)

# Placeholder for explained variance and distortion
explained_variance = {}
distortions = []


# Placeholder for distortion data
distortion_data = []

# Perform dimensionality reduction and clustering for each level of principal components
for n_components in n_components_list:
    distortions_values = []
    print(f"Performing PCA with {n_components} components...")
    # Perform PCA dimensionality reduction
    svd = TruncatedSVD(n_components=n_components)
    start_time = time.time()
    transformed_vector = svd.fit_transform(tfIdfVector)
    end_time = time.time()
    execution_time_pca = end_time - start_time
    print(f"PCA with {n_components} components completed in {execution_time_pca:.2f} seconds")

    # Calculate explained variance
    explained_variance[n_components] = np.sum(svd.explained_variance_ratio_)

    print(f"Performing K-means clustering for PCA components: {n_components}...")
    # Perform clustering for each number of clusters
    for n_clusters in cluster_range:
        start_time = time.time()
        kmeans = KMeans(n_clusters=n_clusters, init='k-means++')
        kmeans.fit(transformed_vector)
        distortion = kmeans.inertia_
        distortions_values.append(distortion)
        distortions.append(
            {'Principal_Components': n_components, 'Number_of_Clusters': n_clusters, 'Distortion': distortion})
        end_time = time.time()
        execution_time_kmeans = end_time - start_time
        print(f"'Principal_Components': {n_components}, 'Number_of_Clusters': {n_clusters}, 'Distortion': {distortion} in {execution_time_kmeans:.2f} seconds")
    plt.figure()
    plt.plot(cluster_range, distortions_values, marker='o')
    plt.title(f'Distortion vs. Number of Clusters (PCA Components: {n_components})')
    plt.xlabel('Number of Clusters')
    plt.ylabel('Distortion')
    plt.grid(True)
    plt.savefig(os.path.join(output_dir, f'distortion_pca_{n_components}.png'))
    plt.close()

# Save distortion values to CSV
distortion_df = pd.DataFrame(distortions)
distortion_df.to_csv(os.path.join(output_dir, 'distortions.csv'), index=False)

# Save explained variance to CSV
explained_variance_df = pd.DataFrame(
    {'Principal_Components': list(explained_variance.keys()), 'Explained_Variance': list(explained_variance.values())})
explained_variance_df.to_csv(os.path.join(output_dir, 'explained_variance.csv'), index=False)

plt.figure()
plt.plot(n_components_list, list(explained_variance.values()), marker='o')
plt.title('Explained Variance vs. Number of Principal Components')
plt.xlabel('Number of Principal Components')
plt.ylabel('Explained Variance')
plt.grid(True)
plt.savefig(os.path.join(output_dir, 'explained_variance.png'))
plt.close()