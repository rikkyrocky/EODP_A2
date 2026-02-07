import csv
import os
'''Tests every genre against every other genre using Wilcoxon rank sum tests 
in order to rank genre preferences for sample, also creates age distribution by rating boxplots for every genre'''
import pandas as pd
from scipy.stats import ranksums
import numpy
import time
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score

def add_column_to_csv(data_list, csv_file, header=None):
    # Check if the CSV file exists
    file_exists = os.path.exists(csv_file)

    # Open the CSV file in read mode to read existing data
    with open(csv_file, 'r', newline='') as infile:
        reader = csv.reader(infile)
        rows = list(reader)

    # Add the new column to existing data
    for i, item in enumerate(data_list):
        # If the file didn't exist, create a new column
        if not file_exists:
            if header is not None:
                rows[i].append(header)
            else:
                rows[i].append('New Column')
        else:
            # Otherwise, append to existing column
            rows[i].append(item)

    # Write the updated data to the CSV file
    with open(csv_file, 'w', newline='') as outfile:
        writer = csv.writer(outfile)
        writer.writerows(rows)

# Genre clusters based on the provided table
genre_clusters = {
    "Mystery, Thriller": [18, 12, 3],
    "True Crime": [1],
    "Non Fiction": [10],
    "Biography - non fiction": [6],
    "Romance": [7, 17],
    "Classics": [16, 2],
    "Horror": [9],
    "Self-Help": [13],
    "Children's": [14],
    "Comedy, graphic novels": [0],
    "Young adult": [19],
    "Science Fiction": [4],
    "Fantasy": [8, 15, 5]
}

# Read the CSV file into a DataFrame
master = pd.read_csv('../master.csv')

# Filter out the 'Error' age bracket
master = master[master['Age-Bracket'] != 'Error']

genre_dfs = {}

for genre, cluster in genre_clusters.items():
    genre_df = master[master['Genre-Cluster'].isin(cluster)]
    #print(age_bracket, genre, len(genre_df))


    genre_dfs[genre] = genre_df




tests = pd.DataFrame(columns=['Age Bracket', 'Genre 1', 'Genre 2', 'Statistic', 'P-Value'])

tested = []
scores = {}
age_bxplt = {}
for genre1, gdf1 in genre_dfs.items():
    grouped = gdf1.groupby('Book-Rating')
    for rating, group in grouped:
        add_column_to_csv(group['Age'].values, "TEMP.csv", str(rating))
        age = group["Age"].values
        for i in range(len(age)):
            age[i] = int(age[i])
        age_bxplt[rating] = age
    plt.figure()
    plt.boxplot(age_bxplt.values(), vert=False)

    # Add title and labels
    plt.title(f'Distribution of Age by Rating for {genre1}')
    plt.xlabel('Age')
    plt.ylabel('Rating')

    plt.savefig(f'ADBR/age_distribution_by_rating_{genre1}.png', dpi=650)

    for genre2, gdf2 in genre_dfs.items():
        if genre2 == genre1:
            continue
        if ([genre1, genre2] in tested):
            continue
        tested.append([genre1, genre2])
        tested.append([genre2, genre1])

        sample1 = gdf1['Book-Rating']
        sample2 = gdf2['Book-Rating']
        statistic, p_value = ranksums(sample1, sample2)

        test = {
            'Genre 1': [genre1],
            'Genre 2': [genre2],
            'Statistic': [statistic],
            'P-Value': [p_value],
            'Mean1': sample1.mean(),
            'Mean2': sample2.mean(),
            'Pop1': len(sample1),
            'Pop2': len(sample2)
        }
        if (p_value <0.05):

            if sample1.mean() > sample2.mean():
                #print("*")
                outcome = f"{test['Genre 1'][0]} preferred over {test['Genre 2'][0]}"
                scores[genre1] = scores.get(genre1, 0) + 1 * abs(statistic)
            else:
                outcome = f"{test['Genre 2'][0]} preferred over {test['Genre 1'][0]}"
                scores[genre2] = scores.get(genre2, 0) + 1 * abs(statistic)


        else:
            outcome = "no statistical significant difference"



        test['Outcome'] = outcome
        tests = pd.concat([tests, pd.DataFrame(test)], ignore_index=True)
ranked_populations = sorted(scores.keys(), key=lambda x: scores[x], reverse=True)




for rank, pop in enumerate(ranked_populations, start=1):
    print(f"{rank}. {pop} (Score: {round(scores[pop], 2)})")


#print(tests)

tests.to_csv('wilcoxon_tests_total.csv', index=False)






'''start = time.time()
sample1 = age_bracket_dfs['Middle Age']['Mystery, Thriller']['Book-Rating']
sample2 = age_bracket_dfs['Middle Age']['Romance']['Book-Rating']
print(sample2.mean())
print(sample1.mean())
#print(sample1.head(2))
#print(sample_2.head(2))
statistic, p_value = ranksums(sample1, sample2)

alpha = 0.05
if p_value < alpha:
    print("Reject the null hypothesis. There is a significant difference between the two samples.")
else:
    print("Fail to reject the null hypothesis. There is no significant difference between the two samples.")
print(p_value)
end = time.time()
print("Elapsed time:", end - start, "seconds")'''

'''# Calculate Wilcoxon rank sum test for each genre within each age bracket
wilcoxon_results = {}
for age_bracket, genre_dfs in age_bracket_dfs.items():
    wilcoxon_results[age_bracket] = {}
    for genre, genre_df in genre_dfs.items():
        ratings_grouped = [genre_df[genre_df['Book-Rating'] == rating]['Book-Rating'] for rating in genre_df['Book-Rating'].unique()]
        if len(ratings_grouped) > 1:
            wilcoxon_results[age_bracket][genre] = ranksums(*ratings_grouped)

# Determine which genres have the highest rating based on Wilcoxon rank sum test
highest_rated_genres = {}
for age_bracket, genre_results in wilcoxon_results.items():
    highest_rated_genres[age_bracket] = max(genre_results, key=lambda x: genre_results[x].statistic)

# Print results
for age_bracket, highest_genre in highest_rated_genres.items():
    print(f"For age bracket '{age_bracket}', the highest rated genre is '{highest_genre}'")'''
