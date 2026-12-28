from fetch import fetch_page
from parser import parse_page

url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
html = fetch_page(url)

product_info = parse_page(html)

print(product_info)