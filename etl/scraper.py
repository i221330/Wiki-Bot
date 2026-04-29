import re
import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Cbot/1.0 (educational RAG project)"}


def scrape_wikipedia(url: str) -> dict:
    response = requests.get(url, headers=HEADERS, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    title_tag = soup.find("h1", {"id": "firstHeading"})
    title = title_tag.get_text(strip=True) if title_tag else url

    content_div = soup.find("div", {"id": "mw-content-text"})
    if not content_div:
        raise ValueError(f"Could not find article content at {url}")

    paragraphs = content_div.find_all("p")
    chunks = []
    for p in paragraphs:
        text = p.get_text(separator=" ", strip=True)
        # Remove footnote markers like [1], [note 2], [edit]
        text = re.sub(r"\[\d+\]|\[note \d+\]|\[edit\]", "", text)
        text = text.strip()
        if len(text) > 40:  # skip near-empty paragraphs
            chunks.append(text)

    return {"title": title, "url": url, "text": "\n\n".join(chunks)}


def scrape_multiple(urls: list[str]) -> list[dict]:
    results = []
    for url in urls:
        print(f"Scraping: {url}")
        doc = scrape_wikipedia(url)
        print(f"  → '{doc['title']}' ({len(doc['text'])} chars)")
        results.append(doc)
    return results
