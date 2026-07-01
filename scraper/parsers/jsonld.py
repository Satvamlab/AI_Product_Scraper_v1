import json


class JsonLDParser:

    def __init__(self, page):

        self.page = page

    def parse(self):

        data = []

        scripts = self.page.locator(
            "script[type='application/ld+json']"
        )

        for i in range(scripts.count()):

            try:

                text = scripts.nth(i).inner_text()

                obj = json.loads(text)

                if isinstance(obj, list):
                    data.extend(obj)
                else:
                    data.append(obj)

            except Exception:
                pass

        return data

    def get_product(self):

        for item in self.parse():

            if isinstance(item, dict):

                if item.get("@type") == "Product":

                    return item

        return {}