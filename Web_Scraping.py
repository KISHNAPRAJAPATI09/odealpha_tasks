import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
books = []

for page in range(1, 6):
    url = BASE_URL.format(page)
    response = requests.get(url, timeout=10)
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    for book in soup.find_all("article", class_="product_pod"):
        title = book.find("h3").find("a")["title"]
        price = book.find("p", class_="price_color").text.strip()
        rating = book.find("p", class_="star-rating")["class"][1]
        availability = book.find("p", class_="instock availability").text.strip()
        books.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability
        })
    print(f"Page {page} done, total: {len(books)}")
    time.sleep(1)

df = pd.DataFrame(books)
df.to_csv("books_dataset.csv", index=False, encoding="utf-8-sig")
print("Saved books_dataset.csv")
print(df.head())