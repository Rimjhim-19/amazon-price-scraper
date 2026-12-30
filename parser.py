from bs4 import BeautifulSoup
from urllib.parse import urljoin

def parse_page(html):
    soup = BeautifulSoup(html, "html.parser")

    # Extract book name
    name = soup.select_one("h1").get_text(strip=True)

    # Extract price
    price = soup.select_one(".price_color").get_text(strip=True)

    # Extract availability
    availability = soup.select_one(".instock.availability").get_text(strip=True)

    # Extract rating
    rating_element = soup.select_one(".star-rating")
    rating = rating_element["class"][1]

    return {
        "name": name,
        "price": price,
        "availability": availability,
        "rating": rating
    }

def parse_products(html):
    soup = BeautifulSoup(html, "html.parser")

    products = soup.find_all("article", class_="product_pod")

    all_products = []

    for product in products:

        name = product.find("h3").find("a")["title"]

        price = product.find("p", class_="price_color").get_text(strip=True)

        product_info = {
            "name": name,
            "price": price
        }

        all_products.append(product_info)

    return all_products

def get_next_page_url(html, current_url):

    soup = BeautifulSoup(html, "html.parser")

    next_page = soup.select_one("li.next a")

    if next_page:
        return urljoin(current_url, next_page["href"])

    return None