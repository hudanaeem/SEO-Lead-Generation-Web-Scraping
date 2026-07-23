import pandas as pd

from scraper import get_page
from scraper import scrape_books
from logger import logger

all_books = []

logger.info("Scraper Started")

for page in range(1, 4):

    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    print(f"Scraping Page {page}...")
    logger.info(f"Scraping Page {page}")

    soup = get_page(url)

    if soup is None:
        logger.error(f"Failed to scrape Page {page}")
        continue

    books = scrape_books(soup)

    all_books.extend(books)

# Create DataFrame
df = pd.DataFrame(all_books)

# Save CSV
df.to_csv(
    "data/books.csv",
    index=False,
    encoding="utf-8-sig"
)

logger.info(f"Total Books Scraped: {len(df)}")
logger.info("CSV Saved Successfully")
logger.info("Scraper Finished")

# Display results
print("\nScraping Completed Successfully!")
print(f"Total Books Scraped: {len(df)}")
print("\nFirst 5 Books:")
print(df.head())
print("\nCSV saved in data/books.csv")