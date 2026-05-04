import requests
from bs4 import BeautifulSoup

BASE_URL = "http://www.paulgraham.com/"

def get_essay_links():
    res = requests.get(BASE_URL + "articles.html")
    soup = BeautifulSoup(res.text, "html.parser")

    links = []
    for a in soup.find_all("a"):
        href = a.get("href")
        if href and href.endswith(".html") and "http" not in href:
            links.append(BASE_URL + href)

    return list(set(links))


def scrape_essay(url):
    res = requests.get(url)
    soup = BeautifulSoup(res.text, "html.parser")

    title = soup.title.text if soup.title else ""
    content = soup.find("td").get_text("\n") if soup.find("td") else ""

    return {
        "title": title,
        "content": content,
        "url": url
    }