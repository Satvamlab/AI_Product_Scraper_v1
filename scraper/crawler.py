import gzip
import requests
import xml.etree.ElementTree as ET


class SitemapCrawler:

    def __init__(self):

        self.visited = set()
        self.urls = set()

    def download(self, url):

        try:

            response = requests.get(
                url,
                timeout=60,
                headers={
                    "User-Agent": "Mozilla/5.0"
                }
            )

            if response.status_code != 200:
                return None

            if url.endswith(".gz"):

                return gzip.decompress(response.content)

            return response.content

        except:

            return None

    def crawl(self, sitemap_url):

        if sitemap_url in self.visited:
            return

        self.visited.add(sitemap_url)

        xml = self.download(sitemap_url)

        if not xml:
            return

        try:

            root = ET.fromstring(xml)

        except:

            return

        # URL Sitemap
        if root.tag.endswith("urlset"):

            for element in root.iter():

                if element.tag.endswith("loc"):

                    if element.text:

                        self.urls.add(
                            element.text.strip()
                        )

        # Sitemap Index
        elif root.tag.endswith("sitemapindex"):

            for element in root.iter():

                if element.tag.endswith("loc"):

                    if element.text:

                        self.crawl(
                            element.text.strip()
                        )

    def get_urls(self):

        return sorted(list(self.urls))