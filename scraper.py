import requests
from bs4 import BeautifulSoup
from config import HEADERS


def get_page(url):

    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=10
        )

        response.raise_for_status()

        return BeautifulSoup(
            response.text,
            "lxml"
        )

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None
    
def scrape_books(soup):

    books = soup.find_all(
        "article",
        class_="product_pod"
    )

    data = []

    for book in books:

        title = book.h3.a.get("title", "No Title")

        price = book.find(
            "p",
            class_="price_color"
        ).text.replace("Â£", "").replace("£", "")

        rating = book.find(
            "p",
            class_="star-rating"
        )["class"][1]

        data.append({
            "Title": title,
            "Price": price,
            "Rating": rating
        })

    return data