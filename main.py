import requests
import random
from bs4 import BeautifulSoup as soup

URL = 'https://www.imdb.com/showtimes/cinema/US/ci1025930/?ref_=shlc_thtr/'
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

def scrape_imdb():
    response = requests.get(URL, headers=headers)
    respText = soup(response.text, "html.parser")

    movies = {}
    for movie in respText.select(".ipc-metadata-list-summary-item"):
        title = movie.select_one("h3.ipc-title__text.ipc-title__text--reduced")
        year = movie.select_one("span.sc-15ac7568-7.cCsint.li-title-metadata-item")
        rating = movie.select_one("span.ipc-rating-star--rating")

        if title and year and rating:
            movies[title.get_text(strip=True)] = {
                "Rating": rating.get_text(),
                "Year": year.get_text(strip=True),
            }

    return movies

def get_random_movie():
    movies = scrape_imdb()

    random_movie, properties = random.choice(list(movies.items()))

    return {
        "Movie Name": random_movie,
        "Rating": properties["Rating"],
        "Year": properties["Year"],
    }
def main():
    phrase = "Here is a random movie suggestion for you:\nMovie Name:\t%s\nRating:\t\t%s\nYear:\t\t%s"
    
    while True:
        option = input("Would you like to get a random movie suggestion? (Y/N): ").strip().upper()

        if option == 'Y' or option == 'YES':
            movie = get_random_movie()
            print(phrase % (movie["Movie Name"], movie["Rating"], movie["Year"]))
        elif option == 'N' or option == 'NO':
            print("Thank you for using the movie suggestion tool. Goodbye!")
            break
        else:
            print("Invalid input. Please select between 'Y' or 'N'.")


main()