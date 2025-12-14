from google import genai
from config import config_obj

client = genai.Client(api_key=config_obj.gemini_api_key)

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Hello, whats the day now?",
)

print(response.text)  