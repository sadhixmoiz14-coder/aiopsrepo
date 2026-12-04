
import os
from google import genai

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

print("Testing Gemini API...")

try:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Reply with exactly: AI WORKING"
    )

    print("SUCCESS!")
    print(response.text)

except Exception as e:
    print("GEMINI ERROR:")
    print(e)

