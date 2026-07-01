import re
from bs4 import BeautifulSoup


def clean_text(text: str) -> str:
    if not text:
        return ""
    return " ".join(text.split())


def get_meta(soup: BeautifulSoup, name: str) -> str:
    tag = soup.find("meta", attrs={"name": name})
    if tag:
        return tag.get("content", "").strip()
    return ""


def get_property(soup: BeautifulSoup, prop: str) -> str:
    tag = soup.find("meta", attrs={"property": prop})
    if tag:
        return tag.get("content", "").strip()
    return ""


def absolute_url(base, url):
    from urllib.parse import urljoin
    return urljoin(base, url)


def extract_price(text):

    if not text:
        return ""

    match = re.search(r"(\d+[,.]?\d*)", text)

    if match:
        return match.group(1)

    return ""