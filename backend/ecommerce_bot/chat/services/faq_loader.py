
import json
import os
def load_faqs():
    try:

        current_dir = os.path.dirname(os.path.abspath(__file__))
        faq_file = os.path.join(current_dir, '..', 'faq.json')
        faq_file = os.path.abspath(faq_file)

        with open(faq_file, 'r') as f:
            faqs = json.load(f)

        return faqs
    except FileNotFoundError:
        print("faq.json file not found.")
        return []

    except json.JSONDecodeError:
        print("Invalid JSON format in faq.json.")
        return []

    except Exception as e:
        print(f"Unexpected error: {e}")
        return []