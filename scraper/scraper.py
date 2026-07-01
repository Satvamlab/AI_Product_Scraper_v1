from concurrent.futures import ThreadPoolExecutor, as_completed

from scraper.extractor import ProductExtractor


class ProductScraper:

    def __init__(self, urls, workers=5):

        self.urls = urls
        self.workers = workers

    def scrape_one(self, url):

        try:

            extractor = ProductExtractor(url)

            product = extractor.extract()

            if not product["status"]:
                return None

            if not product["product"]:
                return None

            return product

        except Exception as e:

            print(f"Error : {url}")
            print(e)

            return None

    def scrape(self):

        products = []

        total = len(self.urls)

        print(f"\nTotal Product URLs : {total}\n")

        with ThreadPoolExecutor(max_workers=self.workers) as executor:

            futures = {
                executor.submit(
                    self.scrape_one,
                    url
                ): url
                for url in self.urls
            }

            count = 0

            for future in as_completed(futures):

                count += 1

                url = futures[future]

                print(
                    f"[{count}/{total}] {url}"
                )

                product = future.result()

                if product:

                    products.append(product)

        print()

        print(
            f"Products Extracted : {len(products)}"
        )

        return products