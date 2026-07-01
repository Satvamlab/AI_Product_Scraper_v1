from bs4 import BeautifulSoup


class OpenGraphParser:

    def __init__(self, html):

        self.soup = BeautifulSoup(html, "lxml")

    def parse(self):

        return {
            "title": self._get("og:title"),
            "description": self._get("og:description"),
            "image": self._get("og:image"),
            "url": self._get("og:url"),
            "type": self._get("og:type")
        }

    def _get(self, prop):

        tag = self.soup.find(
            "meta",
            attrs={"property": prop}
        )

        if tag:

            return tag.get("content", "").strip()

        return ""