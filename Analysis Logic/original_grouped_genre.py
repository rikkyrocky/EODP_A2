import pandas as pd
from get_genre import get_genre
import concurrent.futures
import time
'''Uses get_genre() to get genres for all books in sample'''
# Read the clustered data CSV file
Data = pd.read_csv('../Cleaned Data/Clean-BX-Books-Valid.2.csv')

# Variable to track the number of rows already processed
rows_processed = 0

book_genres_list = []
X = 1358
def process_row(row):
    title = row['Book-Title']
    print(f"Processing: {title}")
    start_time = time.time()
    try:
        genre = get_genre(title)
    except Exception:
        genre = None
    end_time = time.time()
    execution_time = end_time - start_time
    print(f"Title: {title}, Genre: {genre}, Execution time: {execution_time} seconds")
    book_genres_list.append({'Book_Title': title, 'Genre': genre})

calls_counter = 0
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
    futures = []
    for index, row in Data.iterrows():
        if rows_processed < X:
            rows_processed += 1
            continue
        calls_counter += 1
        futures.append(executor.submit(process_row, row))
        # Check if it's time to update the CSV file
        if calls_counter % 50 == 0:
            concurrent.futures.wait(futures, return_when=concurrent.futures.ALL_COMPLETED)
            book_genres = pd.DataFrame(book_genres_list, columns=['Book_Title', 'Genre'])
            book_genres.to_csv('book-genres-group.csv', index=False, mode='a', header=False)
            book_genres_list = []
            futures = []

# Save the remaining book genres to a CSV file
if book_genres_list:
    book_genres = pd.DataFrame(book_genres_list, columns=['Book_Title', 'Genre'])
    book_genres.to_csv('book-genres-group.csv', index=False, mode='a', header=False)
