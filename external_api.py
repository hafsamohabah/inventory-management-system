
import requests

BASE_URL = "https://world.openfoodfacts.org"


def search_product(barcode):
    url = f"{BASE_URL}/api/v2/product/{barcode}.json"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data.get("status") == 1:
            product = data["product"]

            return {
                "name": product.get("product_name", "Unknown"),
                "brand": product.get("brands", "Unknown"),
                "barcode": barcode,
                "category": product.get("categories", "Uncategorized")
            }

        return None

    except requests.RequestException as error:
        print(f"API error: {error}")
        return None


def search_product_by_name(name):
    url = f"{BASE_URL}/cgi/search.pl"

    params = {
        "search_terms": name,
        "search_simple": 1,
        "action": "process",
        "json": 1,
        "page_size": 5
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        products = []

        for product in data.get("products", []):
            products.append({
                "name": product.get("product_name", "Unknown"),
                "brand": product.get("brands", "Unknown"),
                "barcode": product.get("code", ""),
                "category": product.get("categories", "Uncategorized")
            })

        return products

    except requests.RequestException as error:
        print(f"API error: {error}")
        return []
