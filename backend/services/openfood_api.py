import requests
from config import Config

def get_product_info(barcode):
    url = f"{Config.OPENFOOD_API}/{barcode}.json"
    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()
    if "product" not in data:
        return None

    product = data["product"]
    return {
        "barcode": barcode,
        "product_name": product.get("product_name", "Unknown"),
        "brands": product.get("brands", ""),
        "categories": product.get("categories", ""),
        "packaging": product.get("packaging", ""),
        "ingredients_text": product.get("ingredients_text", ""),
        "image_url": product.get("image_url", "")
    }

def get_alternatives(product_name):
    search_url = f"https://world.openfoodfacts.org/cgi/search.pl?search_terms={product_name}&search_simple=1&action=process&json=1"
    response = requests.get(search_url)

    if response.status_code != 200:
        return []

    results = response.json().get("products", [])
    alternatives = []
    for product in results[:5]:
        alternatives.append({
            "product_name": product.get("product_name", "Unknown"),
            "brands": product.get("brands", ""),
            "categories": product.get("categories", ""),
            "image_url": product.get("image_url", "")
        })

    return alternatives
