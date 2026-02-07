import pandas as pd
from multiprocessing import Pool, Process
import time
'''Combines clusters and ratings to create a master CSV'''
# Load datasets
users_df = pd.read_csv("../Cleaned Data/Clean-BX-Ratings-UserInfo.1.csv")
clusters_df = pd.read_csv("../GENRE CLUSTERING/clustered_dataISBN.csv")
regions_df = pd.read_csv("../Regions.csv")

# Define age brackets
age_brackets = {
    "child": range(0, 13),
    "teen": range(13, 19),
    "young adult": range(19, 26),
    "adult": range(25, 56),
    "senior": range(55, 101)
}

# Function to classify age
def classify_age(age):
    for bracket, age_range in age_brackets.items():
        if age in age_range:
            return bracket
    return "Error"  # If age doesn't fall into any bracket


def classify_region(country):
    region = regions_df.loc[regions_df['Country'] == country, 'Region'].values
    return region[0] if len(region) > 0 else "Unknown"




def process_cluster(cluster_col):
    calls = 0
    master_list = []

    for ISBN in clusters_df[cluster_col]:
        ISBN_ratings_users = users_df[users_df["ISBN"].str.zfill(10) == str(ISBN).zfill(10)]

        for _, user_rating in ISBN_ratings_users.iterrows():
            calls += 1
            age_bracket = user_rating["User-Cohort"]
            region = classify_region(user_rating["User-Country"])

            joined_rating = {
                "User-ID": user_rating["User-ID"],
                "ISBN": ISBN,
                "Book-Rating": user_rating["Book-Rating"],
                "Genre-Cluster": cluster_col,
                "Age-Bracket": age_bracket,
                "Region": region,
                "Age": user_rating['User-Age']
            }

            if not (joined_rating['Region'] == 'Unknown' and joined_rating['Age-Bracket'] == 'Error'):
                if calls%1000 ==0:
                    print("\n")
                    print(joined_rating)
                    print(calls)

                master_list.append(joined_rating)

    return master_list


def update_progress():
    while True:
        time.sleep(5)
        print(f"Rows added to master list: {len(master_list)}")


if __name__ == "__main__":
    start_time = time.time()

    # Use multiprocessing Pool to utilize multiple cores
    with Pool(processes=10) as pool:
        master_list = []
        for result in pool.imap_unordered(process_cluster, clusters_df.columns):
            master_list.extend(result)

        # Start the progress update thread
        update_thread = Process(target=update_progress)
        update_thread.start()

        # Wait for the update thread to finish
        update_thread.join()

    # Create MASTER dataframe
    master_df = pd.DataFrame(master_list)

    # Output MASTER dataframe
    print(master_df)

    # Count of values with age brackets not equal to 'Error'
    age_bracket_count = master_df[master_df['Age-Bracket'] != 'Error'].shape[0]
    print("Number of values with age brackets not equal to 'Error':", age_bracket_count)

    # Count of values with regions not equal to 'Unknown'
    region_count = master_df[master_df['Region'] != 'Unknown'].shape[0]
    print("Number of values with regions not equal to 'Unknown':", region_count)

    master_df.to_csv('master.csv', index=False)

    end_time = time.time()
    print("Elapsed time:", end_time - start_time, "seconds")
