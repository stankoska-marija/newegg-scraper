# Newegg  Scraper

A Selenium-based web scraper that collects product data from Newegg's Gaming Desktop PC category and saves it to a CSV file.

## Data Collected

- Product title
- Product description
- Final pricing
- Rating
- Seller name
- Image URL

## Requirements

- Python 3.7+
- Google Chrome
- ChromeDriver (matching your Chrome version)

```bash
pip install selenium
```

## Usage

```bash
python scraper.py
```

Output is written to `PRODUCT_DATA.csv`. You can adjust `MAX_PRODUCTS` and `TOTAL_PAGES` at the top of the script to control how much data is scraped.

## Notes

- The scraper includes randomized delays between requests to avoid rate limiting.
- Products without a title are skipped.
- The browser opens visibly by default; add Chrome headless options if you prefer background execution.
