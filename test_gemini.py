from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

print("Testing Gemini...")

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents="Write a one sentence bedtime story about a rabbit."
    )

    print("\nGemini response:")
    print(response.text)

except Exception as e:
    print("\nGemini error:")
    print(e)