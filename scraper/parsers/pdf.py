from bs4 import BeautifulSoup
from urllib.parse import urljoin


class PDFParser:

    def __init__(self, html, base_url):

        self.soup = BeautifulSoup(html, "lxml")
        self.base_url = base_url

    def get_pdfs(self):

        pdfs = []

        for link in self.soup.find_all("a", href=True):

            href = link["href"]

            if href.lower().endswith(".pdf"):

                href = urljoin(self.base_url, href)

                if href not in pdfs:

                    pdfs.append(href)

        return pdfs