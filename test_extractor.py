from scraper.extractor import ProductExtractor

url = input("Product URL : ").strip()

extractor = ProductExtractor(url)

result = extractor.extract()

print("\nStatus :", result["status"])
print("Title :", result["title"])
print("Canonical :", result["canonical"])
print("Meta :", result["meta_description"])

print("\nProduct")
print(result["product"])

print("\nImages :", len(result["images"]))
print("PDFs :", len(result["pdfs"]))

print("\nMessage :", result["message"])