from urllib.parse import urlparse

import requests
from playwright.sync_api import sync_playwright


class WebsiteAnalyzer:

    def __init__(self, url):

        self.url = url

    def analyze(self):

        result = {
            "status": False,
            "url": "",
            "title": "",
            "domain": "",
            "base_url": "",
            "robots": "",
            "sitemap": "",
            "message": ""
        }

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

                result["status"] = True
                result["url"] = page.url
                result["title"] = page.title()

                parsed = urlparse(page.url)

                base_url = f"{parsed.scheme}://{parsed.netloc}"

                result["domain"] = parsed.netloc
                result["base_url"] = base_url

                browser.close()

            robots = base_url + "/robots.txt"

            try:

                response = requests.get(
                    robots,
                    timeout=15,
                    headers={
                        "User-Agent": "Mozilla/5.0"
                    }
                )

                if response.status_code == 200:

                    result["robots"] = robots

                    for line in response.text.splitlines():

                        if line.lower().startswith("sitemap:"):

                            result["sitemap"] = line.split(":", 1)[1].strip()

                            break

            except:
                pass

            if not result["sitemap"]:

                sitemap = base_url + "/sitemap.xml"

                try:

                    response = requests.get(
                        sitemap,
                        timeout=15,
                        headers={
                            "User-Agent": "Mozilla/5.0"
                        }
                    )

                    if response.status_code == 200:

                        result["sitemap"] = sitemap

                except:
                    pass

        except Exception as e:

            result["message"] = str(e)

        return result