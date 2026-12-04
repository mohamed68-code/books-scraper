# books-scraper

Sample web scraping project.

Scrapes 1000 books from [books.toscrape.com](http://books.toscrape.com) (a practice site made for scraping), cleans the prices, and exports everything to an Excel file.

## What it does

- Loops over all 50 catalogue pages
- Extracts title, price and star rating for each book
- Cleans the price (removes the £ sign, converts to a number)
- Saves the result to `books.xlsx`

## Output columns

| title | price_gbp | rating |
|-------|-----------|--------|

## Run it

```
pip install requests beautifulsoup4 pandas openpyxl
python scraper.py
```

Takes about 30 seconds. The last line printed is `done 1000`.

## Tools

Python, requests, BeautifulSoup, pandas
