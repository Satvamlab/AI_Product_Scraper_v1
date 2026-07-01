class URLClassifier:

    def __init__(self, urls):

        self.urls = urls

    def classify(self):

        result = {
            "products": [],
            "categories": [],
            "brands": [],
            "blogs": [],
            "pdfs": [],
            "images": [],
            "others": []
        }

        for url in self.urls:

            lower = url.lower()

            # PDFs
            if lower.endswith(".pdf"):

                result["pdfs"].append(url)
                continue

            # Images
            if lower.endswith((
                ".jpg",
                ".jpeg",
                ".png",
                ".gif",
                ".webp",
                ".svg"
            )):

                result["images"].append(url)
                continue

            # Blog
            if (
                "/blog/" in lower
                or "/news/" in lower
                or "/202" in lower
                or "/author/" in lower
            ):

                result["blogs"].append(url)
                continue

            # Category
            if (
                "/product-category/" in lower
                or "/category/" in lower
                or "/collection/" in lower
                or "/collections/" in lower
            ):

                result["categories"].append(url)
                continue

            # Brand
            if (
                "/brand/" in lower
                or "/brands/" in lower
                or "/manufacturer/" in lower
            ):

                result["brands"].append(url)
                continue

            # Skip
            if (
                "/product-tag/" in lower
                or "/tag/" in lower
                or "/portfolio/" in lower
                or "/contact" in lower
                or "/about" in lower
                or "/privacy" in lower
                or "/terms" in lower
                or "/my-account" in lower
                or "/cart" in lower
                or "/checkout" in lower
                or "/login" in lower
                or "/register" in lower
            ):

                result["others"].append(url)
                continue

            # Product
            if (
                "/product/" in lower
                or "/products/" in lower
                or "/shop/" in lower
                or "/item/" in lower
            ):

                result["products"].append(url)
                continue

            result["others"].append(url)

        return result