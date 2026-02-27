from .faq_loader import load_faqs
import re


def search_faq(query: str):
     faq_data = load_faqs()
     query_lower = query.lower()
     
     # Remove punctuation from query
     query_cleaned = re.sub(r'[?!.,;:]', '', query_lower)
     query_words = set(query_cleaned.split())
     
     # Access the 'faqs' key from the loaded JSON
     faqs = faq_data.get("faqs", []) if isinstance(faq_data, dict) else faq_data

     # Find matching FAQ
     for faq in faqs:
         question = faq["question"].lower()
         # Remove punctuation from question
         question_cleaned = re.sub(r'[?!.,;:]', '', question)
         question_words = set(question_cleaned.split())
         
         # Check if there's significant word overlap
         common_words = query_words & question_words
         if len(common_words) >= 2:  # Need at least 2 common words
             print(f"DEBUG - FAQ Match found! Common words: {common_words}")
             return faq["answer"]

     print(f"DEBUG - No FAQ match found for query: {query}")
     return None
