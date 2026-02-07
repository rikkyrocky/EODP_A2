import pandas as pd
from scipy.stats import ranksums
import time
'''For each age group, tests every genre against every other genre using Wilcoxon rank sum tests 
in order to rank genre preferences'''
# Genre clusters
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
a_b = pd.read_csv('../master.csv')

# Filter out the 'Error' age bracket
a_b = a_b[a_b['Age-Bracket'] != 'Error']

# Split the DataFrame into smaller DataFrames based on age bracket
age_brackets = a_b['Age-Bracket'].unique()
age_bracket_dfs = {age_bracket: a_b[a_b['Age-Bracket'] == age_bracket] for age_bracket in age_brackets}

for df in age_bracket_dfs:
    print(df, age_bracket_dfs[df]['Book-Rating'].std())


'''for i in age_bracket_dfs:
    print(i, len(age_bracket_dfs[i]))


print('\n')'''


# Further split each age bracket DataFrame based on genre
for age_bracket, age_bracket_df in age_bracket_dfs.items():
    genre_dfs = {}



    for genre, cluster in genre_clusters.items():
        genre_df = age_bracket_df[age_bracket_df['Genre-Cluster'].isin(cluster)]
        #print(age_bracket, genre, len(genre_df))


        genre_dfs[genre] = genre_df

    age_bracket_dfs[age_bracket] = genre_dfs


tests = pd.DataFrame(columns=['Age Bracket', 'Genre 1', 'Genre 2', 'Statistic', 'P-Value'])
age_scores = {}
for age_bracket, gdfs in age_bracket_dfs.items():
    scores = {}
    for genre1, gdf1 in gdfs.items():
        for genre2, gdf2 in gdfs.items():
            if genre2 == genre1:
                continue
            sample1 = gdf1['Book-Rating']
            sample2 = gdf2['Book-Rating']
            statistic, p_value = ranksums(sample1, sample2)

            test = {
                'Age Bracket': [age_bracket],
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
                    outcome = f"{test['Genre 1'][0]} preferred over {test['Genre 2'][0]} for {test['Age Bracket'][0]}"
                    scores[genre1] = scores.get(genre1, 0) + 1 * abs(statistic)
                else:
                    outcome = f"{test['Genre 2'][0]} preferred over {test['Genre 1'][0]} for {test['Age Bracket'][0]}"
                    scores[genre2] = scores.get(genre2, 0) + 1 * abs(statistic)


            else:
                outcome = "no statistical significant difference"



            test['Outcome'] = outcome
            tests = pd.concat([tests, pd.DataFrame(test)], ignore_index=True)
    ranked_populations = sorted(scores.keys(), key=lambda x: scores[x], reverse=True)
    age_scores[age_bracket] = [ranked_populations, scores]
    scores = {}

for age_group, pkg in age_scores.items():
    ranked_populations1=pkg[0]
    scores1=pkg[1]
    print('\n\n')
    print(age_group)
    for rank, pop in enumerate(ranked_populations1, start=1):
        print(f"{rank}. {pop} (Score: {round(scores1[pop],2)})")


#print(tests)

#tests.to_csv('wilcoxon_tests.csv', index=False)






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
