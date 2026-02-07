import os
import pandas as pd
import ast
'''For each cluster, saves a frequency list csv file of every genre within that cluster'''

def generate_genre_frequency_csv(input_file):
    # Read the CSV file
    book_data = pd.read_csv(input_file)

    book_data = book_data.fillna('[]')

    # Create a directory to store the frequency CSV files
    output_directory = 'genre_frequency_files'
    os.makedirs(output_directory, exist_ok=True)


    for column in book_data.columns:

        book_data[column] = book_data[column].apply(ast.literal_eval)

        genre_frequency = {}

        for genres_list in book_data[column]:

            for genre in genres_list:

                genre_frequency[genre] = genre_frequency.get(genre, 0) + 1

        # Sort the frequencies in descending order
        sorted_frequency = {k: v for k, v in sorted(genre_frequency.items(), key=lambda item: item[1], reverse=True)}

        frequency_df = pd.DataFrame.from_dict(sorted_frequency, orient='index', columns=[column]).transpose()

        output_file_path = os.path.join(output_directory, f'{column}_genre_frequency.csv')
        frequency_df.to_csv(output_file_path, index=False)
        print(f"Frequency CSV file saved: {output_file_path}")