from bs4 import BeautifulSoup
from urllib.parse import urljoin


class ImageParser:

    def __init__(self, html, base_url):

        self.soup = BeautifulSoup(html, "lxml")
        self.base_url = base_url

    def get_images(self):

        images = []

        selectors = [
            ".woocommerce-product-gallery img",
            ".product img",
            "img.wp-post-image"
        ]

        for selector in selectors:

            for img in self.soup.select(selector):

                src = (
                    img.get("data-large_image")
                    or img.get("data-src")
                    or img.get("src")
                )

                if src:

                    src = urljoin(self.base_url, src)

                    if src not in images:

                        images.append(src)

        return images