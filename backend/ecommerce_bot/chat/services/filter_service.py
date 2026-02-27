import re
from .product_loader import load_products

def extract_budget(query: str):
    match = re.search(r'under\s*(\d+)', query.lower())
    if match:
        budget = int(match.group(1))
        
        if budget < 100:
            return "too_low"

        if budget > 10000:
            return "too_high"

        return budget
    
    
    return None


def filter_products(query: str):
    products = load_products()
    query_lower = query.lower()
    budget = extract_budget(query)
    
    
    if budget == "too_low":
        return "Budget too low"

    if budget == "too_high":
        return "Budget too high"

    results = []

    for product in products:

    
        # Include products even if out of stock, but check other criteria
        # if not product.get("stock", False):
        #     continue

        if budget and product.get("price", 0) > budget:
            continue

        
        category_match = product.get("category", "").lower() in query_lower

        
        skin_match = any(
            skin in query_lower
            for skin in product.get("skin_type", [])
        )

    
        concern_match = any(
            concern in query_lower
            for concern in product.get("concern", [])
        )
        
        # Also match by product name
        name_match = any(
            word in query_lower
            for word in product.get("name", "").lower().split()
        )

        if category_match or skin_match or concern_match or name_match:
            results.append(product)

    return results
 