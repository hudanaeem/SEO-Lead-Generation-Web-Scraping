# SEO Lead Generation through Web Scraping

## Project Overview

This project automates the extraction of business information from HTML pages.

It demonstrates a complete web scraping pipeline including:

- Downloading/reading HTML
- Parsing HTML using BeautifulSoup
- Extracting structured business information
- Email extraction using Regex
- Phone extraction using Regex
- Data cleaning using Pandas
- Logging
- CSV Export

---

## Technologies

- Python
- BeautifulSoup
- Requests
- Pandas
- Regex
- Logging
- python-dotenv

---

## Features

- Business Name Extraction
- Category Extraction
- Website Extraction
- Email Extraction
- Phone Extraction
- Duplicate Removal
- Missing Data Handling
- CSV Export
- Logging

---

## Run

```bash
python business_scraper.py
```

Custom filename

```bash
python business_scraper.py --output leads.csv
```

---

## Output

```
data/

businesses.csv

businesses_cleaned.csv
```