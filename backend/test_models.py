import os
from dotenv import load_dotenv
load_dotenv()
from google import genai

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
print("Available Models:")
for m in client.models.list():
    print(m.name)
