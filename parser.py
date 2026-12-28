from bs4 import BeautifulSoup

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