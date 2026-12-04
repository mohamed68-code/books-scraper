# books-scraper

Sample data projects: scrape, clean, report.

Scrapes 1000 books from books.toscrape.com (a practice site made for scraping), cleans the prices, and exports everything to an Excel file. Two more scripts clean a messy CSV and build an Excel report.

## Scripts

- `scraper.py`: loops over all 50 catalogue pages, extracts title, price and star rating, cleans the price, and saves `books.xlsx`
- `clean_data.py`: cleans `messy.csv` (trims spaces, fixes name and city case, removes duplicates, turns bad prices into empty values, flags invalid phone numbers) and saves `clean.csv`
- `report.py`: reads `books.xlsx`, prints the average price, the 10 most expensive books and the rating counts, and saves `report.xlsx` with 3 sheets: data, ratings, top10

## Output columns (books.xlsx)

| title | price_gbp | rating |
|-------|-----------|--------|

## Run it

```
pip install requests beautifulsoup4 pandas openpyxl
python scraper.py
python report.py
python clean_data.py
```

`scraper.py` takes about 30 seconds. The last line printed is `done 1000`.

## Tools

Python, requests, BeautifulSoup, pandas
