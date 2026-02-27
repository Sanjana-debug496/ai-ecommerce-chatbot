import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(override=True)

# 1. Use API key from .env file
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file")
    
genai.configure(api_key=api_key)

try:
    print("Connecting to Google AI...")
    # 2. This call asks Google for every model your key is allowed to use
    available_models = genai.list_models()
    
    print("\nModels your API key can access:")
    count = 0
    for m in available_models:
        # We only care about models that can 'generateContent'
        if 'generateContent' in m.supported_generation_methods:
            print(f" - {m.name}")
            count += 1
            
    if count == 0:
        print("No content generation models found. Check if your API key is restricted.")
        
except Exception as e:
    print(f"An error occurred: {e}")