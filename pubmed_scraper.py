import requests
from bs4 import BeautifulSoup

def scrape_pubmed(url):

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    print("Status Code:", response.status_code)   # debug

    soup = BeautifulSoup(response.text, "html.parser")

    # SAFE TITLE
    title_tag = soup.find("h1")
    if title_tag:
        title = title_tag.get_text(strip=True)
    else:
        title = "No Title Found"

    # SAFE ABSTRACT
    abstract_tag = soup.find("div", class_="abstract")
    if abstract_tag:
        abstract = abstract_tag.get_text(strip=True)
    else:
        abstract = "No Abstract Found"

    return {
        "source_type": "pubmed",
        "title": title,
        "abstract": abstract
    }