import requests
import random
import time
from bs4 import BeautifulSoup
from bs4.diagnose import diagnose
'''A function which takes a title and scrapes goodreads to return the accompanying genres'''
def extract_n_genre(html_content, n):

    #print(html_content)
    # Parse the HTML content
    soup = BeautifulSoup(html_content, 'html.parser')

    # Find all genre buttons
    genre_buttons = soup.find_all('a', class_='Button Button--tag-inline Button--small')

    if genre_buttons:
        # Extract the text of the first genre button
        n_genres =[]
        for i in range(n, len(genre_buttons)+1):
            try:
                n_genre = genre_buttons[i].text.strip()
            except IndexError:
                break
            n_genres.append(n_genre)
        return n_genres
    else:
        raise Exception
        return "Genre not found"

def find_book_from_search(html_content):

    # Parse the HTML content of the search results page
    soup = BeautifulSoup(html_content, 'html.parser')

    # Find the link to the book's page
    book_link = soup.find('a', class_='bookTitle')
    if not book_link:
        #print("*")
        book_link = soup.find('a', class_='bookCover')
    return book_link




def get_genre(book_title):
    time.sleep(random.uniform(0.1, 0.4))
    json =0;
    book_title = book_title.replace(" ", "+")
    # Generate a random user agent


    # URL of the search results page
    search_url = f"https://www.goodreads.com/search?q={book_title}"

    # Send a GET request to the search results page with the random user agent
    response = requests.get(search_url)
    try:
        json_response = response.json()
        if 'content_html' in json_response:

            html_content = json_response['content_html']
            json = 1

            #print("*")
        else:
            return "Failed to retrieve search results page"
    except ValueError:
        # Content is not in JSON format, continue with parsing HTML
        pass



    #save_html(response.text, f"{book_title}_search_results.html")

    # Check if the request was successful
    if response.status_code == 200 or json:
        if not json:

            book_link = find_book_from_search(response.content)
        else:

            book_link = find_book_from_search(html_content)
            #print(book_link)

        if book_link:
            # Extract the href attribute to get the URL of the book's page
            book_url = book_link['href']

            # Construct the full URL of the book's page
            full_book_url = f"https://www.goodreads.com{book_url}"

            # Send a GET request to the book's page
            book_response = requests.get(full_book_url)

            # Save HTML for debugging

            # Check if the request to the book's page was successful
            if book_response.status_code == 200:
                # Extract the first genre from the search results page
                first_genre = extract_n_genre(book_response.content, 0)
                if first_genre == "Fiction":
                    #print(extract_n_genre(book_response.content, 1))
                    return extract_n_genre(book_response.content, 1)
                else:
                    #print(first_genre)
                    return first_genre
            else:
                return None
        else:
            return None
    else:
        return None


''' List of books
books = ["To Kill a Mockingbird", "1984", "The Great Gatsby", "How to end a love story", "Percy Jackson",
         "Never Let Me Go", "Breasts and Eggs", "Algorithms to live by"]

# Get genre for each book
for book in books:
    genre = get_genre(book)
    print(f"Genre for '{book}': {genre}")

    # Introduce a delay between requests
    time.sleep(random.uniform(0.2, 0.9))  # Random delay between 1 and 3 seconds
'''