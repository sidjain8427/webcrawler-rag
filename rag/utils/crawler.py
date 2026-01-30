# crawler.py

from playwright.sync_api import sync_playwright
from langchain_core.documents import Document
from bs4 import BeautifulSoup


def clean_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()

    text = soup.get_text(separator="\n")
    lines = [l.strip() for l in text.splitlines() if l.strip()]

    return "\n".join(lines)


def load_page(url: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(url, wait_until="networkidle")
        page.wait_for_timeout(3000)

        html = page.content()
        browser.close()

    content = clean_html(html)

    return [Document(
        page_content=content,
        metadata={"source": url},
    )]
