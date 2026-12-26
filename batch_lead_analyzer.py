import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 1. A Python list containing 3 messy lead messages
leads = [
    """Hey, we run a boutique retail chain in Chicago with 12 stores.
    We're looking to source full-grain leather belts for our upcoming fall collection.
    Can you share your wholesale MOQ and pricing? - Mark, Buyer at Heartland Apparel""",

    """Hi, I'm Sarah from Urban Stitch in Austin. We need 50 custom braided belts
    for a local pop-up next month. Do you do small batches?""",

    """Hello, my name is David and I manage sourcing for Apex Outdoor Gear (80 locations).
    We're reviewing new leather belt suppliers for Q3 2027. Please send your catalog."""
]

# 2. Loop through each lead one by one
for index, messy_text in enumerate(leads, start=1):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"""Extract the following details from this message as clean JSON:
        - company_name
        - contact_name
        - product_interest
        - fit_score (1 to 10)
        - next_action

        Message:
        {messy_text}""",
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        ),
    )

    print(f"\n--- Lead {index} ---")
    print(response.text)
