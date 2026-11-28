import json

FILE_NAME = "products.json"




def load_products():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            products = json.load(file)
            return products

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []


def save_products(products):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(
            products,
            file,
            indent=4,
            ensure_ascii=False
        )