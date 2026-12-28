from bs4 import BeautifulSoup

html = """
<html>
    <body>

        <h1 class="product-name">Sony Headphones</h1>

        <p class="price">₹4,999</p>

        <p class="rating">4.3 stars</p>

        <p id="availability">In Stock</p>

    </body>
</html>
"""

soup = BeautifulSoup(html, "html.parser")

name = soup.select_one(".product-name")
price = soup.select_one(".price")
rating = soup.select_one(".rating")
availability = soup.select_one("#availability")

print("Product:", name.get_text(strip=True))
print("Price:", price.get_text(strip=True))
print("Rating:", rating.get_text(strip=True))
print("Availability:", availability.get_text(strip=True))