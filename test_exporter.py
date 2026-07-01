from scraper.scraper import ProductScraper
from scraper.exporter import ProductExporter

urls = [
    "https://ivfcares.com/product/1-glove-box-holder-acrylic-clear/"
]

scraper = ProductScraper(urls)

products = scraper.scrape()

exporter = ProductExporter()

files = exporter.export(products)

print()

print(files)