import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

messy_text = """
Hey, we run a boutique retail chain in Chicago with 12 stores.
We're looking to source full-grain leather belts for our upcoming fall collection.
Can you share your wholesale MOQ and pricing? - Mark, Buyer at Heartland Apparel
"""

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

print(response.text)
