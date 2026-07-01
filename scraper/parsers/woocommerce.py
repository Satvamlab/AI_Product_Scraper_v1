from bs4 import BeautifulSoup


class WooCommerceParser:

    def __init__(self, html):

        self.soup = BeautifulSoup(html, "lxml")

    def is_product(self):

        selectors = [
            ".product",
            ".single-product",
            ".product-type-simple",
            ".product-type-variable",
            ".woocommerce-product-gallery",
            "form.cart"
        ]

        for selector in selectors:

            if self.soup.select_one(selector):
                return True

        return False

    def get_name(self):

        selectors = [
            "h1.product_title",
            "h1.entry-title",
            "h1"
        ]

        for selector in selectors:

            tag = self.soup.select_one(selector)

            if tag:
                return tag.get_text(strip=True)

        return ""

    def get_price(self):

        selectors = [
            ".price",
            ".woocommerce-Price-amount",
            "p.price"
        ]

        for selector in selectors:

            tag = self.soup.select_one(selector)

            if tag:
                return tag.get_text(" ", strip=True)

        return ""

    def get_sku(self):

        tag = self.soup.select_one(".sku")

        if tag:
            return tag.get_text(strip=True)

        return ""

    def get_description(self):

        selectors = [
            "#tab-description",
            ".woocommerce-product-details__short-description",
            ".product-short-description"
        ]

        for selector in selectors:

            tag = self.soup.select_one(selector)

            if tag:
                return tag.get_text(" ", strip=True)

        return ""