import requests
from bs4 import BeautifulSoup
import json
import time
import os

BASE_URL = "http://www.paulgraham.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

def get_links():
    res = requests.get(BASE_URL + "articles.html", headers=headers)
    soup = BeautifulSoup(res.text, "html.parser")

    links = []
    for a in soup.find_all("a"):
        href = a.get("href")

        if href and href.endswith(".html") and "http" not in href:
            links.append(BASE_URL + href)

    return list(set(links))


def scrape(url):
    res = requests.get(url, headers=headers)
    soup = BeautifulSoup(res.text, "html.parser")

    title = soup.title.text.strip() if soup.title else "No Title"

    # Correct content extraction
    tds = soup.find_all("td")

    content = ""
    if len(tds) > 1:
        content = tds[1].get_text(separator="\n").strip()

    # fallback
    if not content:
        content = soup.get_text("\n").strip()

    return {
        "title": title,
        "content": content,
        "url": url
    }


def main():
    print("Fetching links...")
    links = get_links()
    print("Total essays:", len(links))

    all_essays = []

    os.makedirs("data", exist_ok=True)

    for i, link in enumerate(links):
        try:
            print(f"[{i+1}] Scraping:", link)
            data = scrape(link)
            all_essays.append(data)

            # ✅ save progress after each essay (very important)
            with open("data/essays.json", "w", encoding="utf-8") as f:
                json.dump(all_essays, f, indent=2, ensure_ascii=False)

            time.sleep(1)

        except Exception as e:
            print("Error:", e)

    print("Done ✅")


if __name__ == "__main__":
    main()