from scraper.amazon_scraper import scrape_amazon


def scrape_product(url):

    # Detect website
    if "amazon" in url:
        return scrape_amazon(url)

    else:
        return {
            "error": "Website not supported yet"
        }


# Test block
if __name__ == "__main__":

    product_url = input("Enter product URL: ")

    result = scrape_product(product_url)

    print("\nScraped Product Data:")
    print(result)