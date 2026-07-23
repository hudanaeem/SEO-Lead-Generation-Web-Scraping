from bs4 import BeautifulSoup
import pandas as pd
import re
import argparse

from logger import logger
from cleaner import clean_data
from utils import get_timestamp


def load_html(file_name):
    """
    Load HTML file and return BeautifulSoup object.
    """
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            html = file.read()

        return BeautifulSoup(html, "lxml")

    except FileNotFoundError:
        logger.error(f"{file_name} not found.")
        print(f"Error: {file_name} not found.")
        return None


def scrape_businesses(soup):
    """
    Extract business information from HTML.
    """
    businesses = soup.find_all("div", class_="business")

    data = []

    for business in businesses:

        name = business.find("h2").text.strip()

        category = business.find(
            "p",
            class_="category"
        ).text.strip()

        website = business.find(
            "a",
            class_="website"
        )["href"]
        text = business.get_text()

        email = re.search(
         r'[\w\.-]+@[\w\.-]+\.\w+',
        text
        )
        email = email.group() if email else "Not Available"

        phone = re.search(
         r'\+?\d[\d\-\s]{7,}\d',
         text
         )
        phone = phone.group() if phone else "Not Available"

        data.append({
         "Business Name": name,
         "Category": category,
         "Website": website,
         "Email": email,
         "Phone": phone
         })

    return data


def main():

    logger.info("Business Scraper Started")

    parser = argparse.ArgumentParser(
    description="Business Directory Scraper"
    )

    parser.add_argument(
    "--output",
    default=None,
    help="Output CSV filename"
    )

    args = parser.parse_args()

    if args.output:

     output_file = f"data/{args.output}"

    else:

     timestamp = get_timestamp()

     output_file = f"data/businesses_{timestamp}.csv"
 
    soup = load_html("business_directory.html")

    if soup is None:
        return

    data = scrape_businesses(soup)

    df = pd.DataFrame(data)

    df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
    )

    logger.info(f"Total Businesses Scraped: {len(df)}")
    logger.info("Business CSV Saved Successfully")
    logger.info("Business Scraper Finished")

    clean_df = clean_data(
    output_file,
    "data/businesses_cleaned.csv"
    )
    print("\nBusiness Scraping Completed Successfully!")
    print(f"Total Businesses: {len(df)}")
    print("\nFirst 5 Businesses:\n")
    print(df.head())
    print(f"\nCSV saved to: {output_file}")


if __name__ == "__main__":
    main()