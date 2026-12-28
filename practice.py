from bs4 import BeautifulSoup

html = """
<p class="price_color">£51.77</p>
<p class="instock availability">In stock (22 available)</p>
<p class="star-rating Three"></p>
<h1>A Light in the Attic</h1>
"""

soup = BeautifulSoup(html, "html.parser")

title = soup.select_one("h1").get_text(strip=True)
price = soup.select_one(".price_color").get_text(strip=True)
availability = soup.select_one(".instock.availability").get_text(strip=True)
rating = soup.select_one(".star-rating")["class"][1]

print("Title:", title)
print("Price:", price)
print("Availability:", availability)
print("Rating:", rating)