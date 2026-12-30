from fetch import fetch_page
from parser import parse_products
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import csv

url = "https://books.toscrape.com/"

all_products = []

while url:

    print("Scraping:", url)

    html = fetch_page(url)

    products = parse_products(html)

    all_products.extend(products)

    soup = BeautifulSoup(html, "html.parser")

    next_page = soup.select_one("li.next a")

    if next_page:
        url = urljoin(url, next_page["href"])
    else:
        url = None

print("Total products scraped:", len(all_products))

with open("all_products.csv", "w", newline="", encoding="utf-8-sig") as file:

    writer = csv.DictWriter(file, fieldnames=["name", "price"])

    writer.writeheader()

    writer.writerows(all_products)

print("All products saved successfully!")