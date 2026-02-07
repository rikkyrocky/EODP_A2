import pandas as pd
import random
from get_genre import get_genre

'''Uses the title clustering CSV as well as get_genre() to return genres for a random sample of each cluster, in order to classify the cluster'''





# Read the clustered data CSV file
clustered_data = pd.read_csv('../TITLE CLUSTERING/clustered_data.csv')

# Create an empty list to store book genres
book_genres_list = []

# Counter for get_genre calls
calls_counter = 0
upto = 273
caughtup = False

# Iterate through each column (cluster) in the DataFrame
for cluster_id, column in clustered_data.items():
    cluster_id = int(cluster_id)
    if (cluster_id != upto) and not caughtup:
        continue
    else:
        print("****")
        caughtup = True
    print(str(cluster_id) + "**************")
    # Get the number of books in the cluster
    num_books = column.count()

    # Determine the percentage of books to select based on cluster size
    if 6 <= num_books < 20:
        select_percentage = 0.5
    elif 20 <= num_books < 30:
        select_percentage = 0.4
    elif 30 <= num_books < 100:
        select_percentage = 0.3
    else:
        continue  # Skip clusters with less than 10 books or more than 100 books

    # Randomly select books based on the determined percentage
    selected_books = column.dropna().sample(frac=select_percentage, random_state=42)

    # Iterate through selected books and get their genres
    for book_title in selected_books:
        try:
            genre = get_genre(book_title)
        except Exception:
            pass
        book_genres_list.append({'Cluster_ID': cluster_id,
                                 'Book_Title': book_title,
                                 'Genre': genre})
        calls_counter += 1

        # Check if it's time to update the CSV file
        if calls_counter % 10 == 0:
            book_genres = pd.DataFrame(book_genres_list, columns=['Cluster_ID', 'Book_Title', 'Genre'])
            book_genres.to_csv('book-genres-nofiction.csv', index=False, mode='a', header=False)
            book_genres_list = []

# Save the remaining book genres to a CSV file
if book_genres_list:
    book_genres = pd.DataFrame(book_genres_list, columns=['Cluster_ID', 'Book_Title', 'Genre'])
    book_genres.to_csv('book-genres-nofiction.csv', index=False, mode='a', header=False)
