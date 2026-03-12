import requests
from bs4 import BeautifulSoup


def scrape_amazon(url):

    # Better generic headers to bypass basic Amazon protections
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive"
    }

    # Send request to Amazon page
    try:
        response = requests.get(url, headers=headers, timeout=10)
    except Exception as e:
        return {"error": f"Request failed: {str(e)}"}

    if response.status_code != 200:
        return {"error": f"Failed to load page. Status: {response.status_code}"}

    soup = BeautifulSoup(response.text, "html.parser")

    # Product Name
    try:
        name = soup.find("span", {"id": "productTitle"}).get_text().strip()
    except:
        name = "Not found"

    # Price
    try:
        price = soup.find("span", {"class": "a-offscreen"}).get_text().strip()
    except:
        price = "Not found"

    # Rating
    try:
        rating = soup.find("span", {"class": "a-icon-alt"}).get_text().strip()
    except:
        rating = "Not found"

    # Brand
    try:
        brand = soup.find("a", {"id": "bylineInfo"}).get_text().strip()
    except:
        brand = "Not found"

    # Return clean data
    product_data = {
        "name": name,
        "price": price,
        "rating": rating,
        "brand": brand,
        "url": url
    }

    return product_data


# Test block
if __name__ == "__main__":

    test_url = input("Enter Amazon product URL: ")

    data = scrape_amazon(test_url)

    print("\nProduct Details:")
    print(data)