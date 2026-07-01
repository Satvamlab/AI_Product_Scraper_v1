from playwright.sync_api import sync_playwright

from scraper.parsers.jsonld import JsonLDParser
from scraper.parsers.opengraph import OpenGraphParser
from scraper.parsers.woocommerce import WooCommerceParser
from scraper.parsers.images import ImageParser
from scraper.parsers.pdf import PDFParser


class ProductExtractor:

    def __init__(self, url: str):

        self.url = url

    def extract(self):

        result = {
            "status": False,
            "url": self.url,
            "title": "",
            "html": "",
            "canonical": "",
            "meta_description": "",
            "json_ld": [],
            "open_graph": {},
            "product": {},
            "images": [],
            "pdfs": [],
            "message": ""
        }

        browser = None

        try:

            with sync_playwright() as p:

                browser = p.chromium.launch(headless=True)

                page = browser.new_page()

                page.set_default_navigation_timeout(60000)

                page.goto(
                    self.url,
                    wait_until="domcontentloaded"
                )

                page.wait_for_load_state("networkidle")

                html = page.content()

                result["status"] = True
                result["title"] = page.title()
                result["html"] = html

                # Canonical
                try:
                    canonical = page.locator(
                        "link[rel='canonical']"
                    ).get_attribute("href")

                    if canonical:
                        result["canonical"] = canonical

                except Exception:
                    pass

                # Meta Description
                try:
                    description = page.locator(
                        "meta[name='description']"
                    ).get_attribute("content")

                    if description:
                        result["meta_description"] = description

                except Exception:
                    pass

                # JSON-LD
                jsonld = JsonLDParser(page)

                result["json_ld"] = jsonld.parse()

                result["product"] = jsonld.get_product()

                # OpenGraph
                og = OpenGraphParser(html)

                result["open_graph"] = og.parse()

                # WooCommerce
                woo = WooCommerceParser(html)

                if woo.is_product():

                    result["product"].setdefault(
                        "name",
                        woo.get_name()
                    )

                    result["product"].setdefault(
                        "price",
                        woo.get_price()
                    )

                    result["product"].setdefault(
                        "sku",
                        woo.get_sku()
                    )

                    result["product"].setdefault(
                        "description",
                        woo.get_description()
                    )

                # Images
                image_parser = ImageParser(
                    html,
                    self.url
                )

                result["images"] = image_parser.get_images()

                # PDFs
                pdf_parser = PDFParser(
                    html,
                    self.url
                )

                result["pdfs"] = pdf_parser.get_pdfs()

        except Exception as e:

            result["message"] = str(e)

        finally:

            try:
                if browser:
                    browser.close()
            except Exception:
                pass

        return result