from bs4 import BeautifulSoup

def parse_page(html):
    soup = BeautifulSoup(html, "html.parser")

    title = soup.find("title")

    if title:
        title = title.get_text(strip=True)
    else:
        title = "No title found"

    heading = soup.find("h1")

    if heading:
        heading = heading.get_text(strip=True)
    else:
        heading = "No heading found"

    return {
        "title": title,
        "heading": heading
    }