# EODPA2
EODP A2 group4 workshop12

# Project README

This repository contains scripts and files related to the analysis of book data, focusing on clustering books based on titles and genres, as well as analyzing genre preferences across different age groups. Below is a summary of the purpose of each file and directory in this repository:

## Files:

### cluster_genre.py
- **Purpose:** Utilizes the title clustering CSV along with `get_genre()` function to assign genres to a random sample of each cluster, facilitating the classification of the clusters.
- **Required Library:** pandas

### Distortion_Explained_variance_testing.py
- **Purpose:** Performs Principal Component Analysis (PCA) at various levels of components and K-means clustering at various levels of clusters. Outputs graphs for distortion and explained variance against the above independent variables.
- **Required Libraries:** pandas, ast, sklearn.feature_extraction.text, matplotlib.pyplot, sklearn.cluster, sklearn.decomposition, numpy, time

### genre_clustering.py
- **Purpose:** Clusters books based on scraped genres, adapted from `title_clustering.py`.
- **Required Libraries:** pandas, ast, sklearn.feature_extraction.text, matplotlib.pyplot, sklearn.cluster, sklearn.decomposition, numpy, time

### genre_frequency.py
- **Purpose:** For each cluster, saves a frequency list CSV file of every genre within that cluster.
- **Required Library:** pandas, ast 

### get_genre.py
- **Purpose:** A function which takes a title and scrapes Goodreads to return the accompanying genres.
- **Required Libraries:** requests, random, time, bs4

### master_set.py
- **Purpose:** Combines clusters and ratings to create a master CSV.
- **Required Libraries:** multiprocessing, pandas
- **Note:** adjust line 77 for number of cores

### original_grouped_genre.py
- **Purpose:** Uses `get_genre()` to get genres for all books in a sample.
- **Required Libraries:** concurrent.futures, pandas
- **Note:** adjust line 28 for number of cores

### Sample_size chart.py
- **Purpose:** Creates a stacked bar chart for sample size.
- **Required Libraries:** matplotlib.pyplot, pandas

### title_clustering.py
- **Purpose:** Clusters books based on titles.
- **Required Libraries:** pandas, ast, sklearn.feature_extraction.text, matplotlib.pyplot, sklearn.cluster, sklearn.decomposition, numpy, time

### wilcoxon.py
- **Purpose:** For each age group, tests every genre against every other genre using Wilcoxon rank sum tests to rank genre preferences for each age group.
- **Required Libraries:** pandas, scipy.stats, matplotlib.pyplot

### wilcoxon_total.py
- **Purpose:** Tests every genre against every other genre using Wilcoxon rank sum tests to rank genre preferences for the sample. Also creates age distribution by rating boxplots for every genre.
- **Required Libraries:** pandas, scipy.stats

## Directories:

### ADBR
- **Purpose:** Contains age distributions by rating graphs.

### Analysis Logic
- **Purpose:** Main Python analysis logic files.

### Cleaned Data
- **Purpose:** Contains preprocessed and cleaned data.

### Descriptive_figures
- **Purpose:** Contains histograms of age and rating in the sample.

### EV_Distortion_Graphs
- **Purpose:** Evaluative metrics of machine learning model, used to determine the number of principal components and number of clusters.

### GENRE CLUSTERING
- **Purpose:** Contains files related to books clustered by genre.

### Genre Frequency Files
- **Purpose:** Contains descriptive files for clusters.

### Original Data
- **Purpose:** Contains the original data.

### PreProcessing Logic
- **Purpose:** Contains preprocessing Python logic.

### TITLE CLUSTERING
- **Purpose:** Contains files related to clustering of books by title.

### Wilcoxon tests
- **Purpose:** Contains the output of all Wilcoxon tests.

This README provides an overview of the files and directories present in this repository and their respective purposes. For detailed instructions on running scripts or understanding the analysis, refer to individual file comments or documentation.
