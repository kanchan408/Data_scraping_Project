import requests
from bs4 import BeautifulSoup

def scrape_blog(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text,"html.parser")

    title = soup.title.text

    paragraphs = soup.find_all("p")

    content = [p.text for p in paragraphs]

    return {
        "source_url": url,
        "source_type": "blog",
        "title": title,
        "content": content
    }