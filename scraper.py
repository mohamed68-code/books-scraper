import requests, time
from bs4 import BeautifulSoup
import pandas as pd

rows = []
for page in range(1, 51):
    url = f"http://books.toscrape.com/catalogue/page-{page}.html"
    r = requests.get(url)
    r.encoding = "utf-8"
    soup = BeautifulSoup(r.text, "html.parser")
    for p in soup.select("article.product_pod"):
        title = p.h3.a["title"]
        price = float(p.select_one(".price_color").text.replace("£", ""))
        rating = p.select_one("p.star-rating")["class"][1]
        rows.append({"title": title, "price_gbp": price, "rating": rating})
    print("page", page, "total", len(rows))
    time.sleep(0.5)

pd.DataFrame(rows).to_excel("books.xlsx", index=False)
print("done", len(rows))
