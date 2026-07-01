from scraper.scraper import ProductScraper

urls = [

    "https://ivfcares.com/product/1-glove-box-holder-acrylic-clear/",

    "https://ivfcares.com/product/3-glove-box-holder-acrylic-clear/"
]

scraper = ProductScraper(
    urls,
    workers=2
)

products = scraper.scrape()

print()

for product in products:

    print(product["product"].get("name"))