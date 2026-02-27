from langchain.tools import tool
from .filter_service import filter_products
from .faq_service import search_faq


@tool
def product_search_tool(query: str) -> str:
    """
    Search skincare products based on user query.
    Returns matching product details as a string.
    """
    print("PRODUCT SEARCH TOOL CALLED WITH:", query)

    products = filter_products(query)
    if not products:
        return "I'm sorry, I couldn't find that information in our product database."

    # Build product info
    product_list = []
    for p in products:
        name = p.get("name") if isinstance(p, dict) else getattr(p, "name", "Unknown")
        price = p.get("price") if isinstance(p, dict) else getattr(p, "price", "N/A")
        skin_types = ", ".join(p.get("skin_type", [])) if isinstance(p, dict) else "N/A"
        stock = p.get("stock", True) if isinstance(p, dict) else True
        
        stock_status = "(In Stock)" if stock else "(Out of Stock)"
        product_list.append(f"{name} (Price: {price}, Suitable for: {skin_types}) {stock_status}")

    return "\n".join(product_list)


@tool
def faq_search_tool(query: str) -> str:
    """
    Use this tool to search FAQ information related to skincare.
    Returns relevant FAQ answers as a string.
    """
    answer = search_faq(query)
    if not answer:
        return "FAQ not found."
    return answer
