from fetch import fetch_page
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import csv

url = "https://books.toscrape.com/"

all_products = []

while url:

    print("Scraping:", url)

    html = fetch_page(url)

    soup = BeautifulSoup(html, "html.parser")

    products = soup.find_all("article", class_="product_pod")

    for product in products:

        name = product.find("h3").find("a")["title"]

        price = product.find("p", class_="price_color").get_text(strip=True)

        product_info = {
            "name": name,
            "price": price
        }

        all_products.append(product_info)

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

print("Total products scraped:", len(all_products))