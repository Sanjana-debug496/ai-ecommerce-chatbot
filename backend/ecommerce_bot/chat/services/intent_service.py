
from typing import Literal

def detect_intent(query: str) -> Literal["faq", "product_query"]:
    faq_keywords = ["shipping", "return", "refund", "cod", "cash on delivery", "delivery", "international", "cancellation", "support"]
    

    query_lower = query.lower()

    if any(keyword in query_lower for keyword in faq_keywords):
        return "faq"
    else:
        return "product_query"