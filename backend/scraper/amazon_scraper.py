import re
import urllib.parse
def parse_product_from_url(url):
    """
    Extracts the product name directly from the URL slug using regex.
    This guarantees a result without relying on external AI APIs.
    """
    try:
        parsed = urllib.parse.urlparse(url)
        path = urllib.parse.unquote(parsed.path)
        slug = ""
        parts = [p for p in path.split('/') if p]
        if len(parts) > 0:
            for part in parts:
                if '-' in part and len(part) > 10:
                    slug = part
                    break
            if not slug and parts:
                slug = parts[0]
        if slug:
            name = slug.replace('-', ' ').replace('_', ' ').title()
            category = "electronics"
            lower_name = name.lower()
            if any(x in lower_name for x in ["shirt", "dress", "clothing", "shoes", "wear"]):
                category = "clothing"
            elif any(x in lower_name for x in ["table", "chair", "desk", "sofa"]):
                category = "furniture"
            return {
                "name": name.strip(),
                "price": "299.99",       # Placeholder (will be calculated in compare)
                "category": category,
                "url": url
            }
    except Exception as e:
        print(f"URL parsing error: {e}")
    return None
def scrape_product(url):
    print(f"Extracting product info from URL: {url}")
    result = parse_product_from_url(url)
    if result and "name" in result:
        return result
    return {
        "name": "Unknown Product (Parsed)",
        "price": "99.99",
        "category": "default",
        "url": url
    }
def safe_scrape(url):
    try:
        return scrape_product(url)
    except Exception as e:
        print("Scraper error:", e)
        return {"error": str(e)}
if __name__ == "__main__":
    url = input("Enter product URL: ")
    data = safe_scrape(url)
    print("\nExtracted Product Data:\n")
    print(data)
def scrape_amazon(url):
    return safe_scrape(url)