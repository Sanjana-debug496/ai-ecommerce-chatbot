import json
import os

def load_products():
    try:

        current_dir = os.path.dirname(os.path.abspath(__file__))
        products_file = os.path.join(current_dir, '..', 'products.json')
        products_file = os.path.abspath(products_file)


        with open(products_file, 'r') as f:
            products = json.load(f)

        return products
    except FileNotFoundError:
        print("products.json file not found.")
        return []

    except json.JSONDecodeError:
        print("Invalid JSON format in products.json.")
        return []

    except Exception as e:
        print(f"Unexpected error: {e}")
        return []