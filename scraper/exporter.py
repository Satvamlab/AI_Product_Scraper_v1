import json
from pathlib import Path

import pandas as pd


class ProductExporter:

    def __init__(self, output_dir="output"):

        self.output_dir = Path(output_dir)

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

    def normalize(self, products):

        rows = []

        for product in products:

            data = product.get("product", {})

            row = {
                "URL": product.get("url", ""),
                "Name": data.get("name", ""),
                "SKU": data.get("sku", ""),
                "Brand": data.get("brand", ""),
                "Category": data.get("category", ""),
                "Price": data.get("price", ""),
                "Currency": data.get("currency", ""),
                "Availability": data.get("availability", ""),
                "Description": data.get("description", ""),
                "Images": "\n".join(product.get("images", [])),
                "PDFs": "\n".join(product.get("pdfs", []))
            }

            rows.append(row)

        return rows

    def export_excel(self, products):

        rows = self.normalize(products)

        file = self.output_dir / "products.xlsx"

        df = pd.DataFrame(rows)

        df.to_excel(
            file,
            index=False
        )

        return file

    def export_csv(self, products):

        rows = self.normalize(products)

        file = self.output_dir / "products.csv"

        df = pd.DataFrame(rows)

        df.to_csv(
            file,
            index=False,
            encoding="utf-8-sig"
        )

        return file

    def export_json(self, products):

        file = self.output_dir / "products.json"

        with open(
            file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                products,
                f,
                indent=4,
                ensure_ascii=False
            )

        return file

    def export(self, products):

        excel = self.export_excel(products)

        csv = self.export_csv(products)

        js = self.export_json(products)

        return {
            "excel": str(excel),
            "csv": str(csv),
            "json": str(js)
        }