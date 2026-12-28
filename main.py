from fetch import fetch_page
from parser import parse_page

url = "https://example.com"

html = fetch_page(url)

product_info = parse_page(html)

print(product_info)