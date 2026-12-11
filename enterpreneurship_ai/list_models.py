import requests
from config import GROQ_API_KEY

# Ask Groq which models are active for this API key
url = "https://api.groq.com/openai/v1/models"
headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}

response = requests.get(url, headers=headers)
response.raise_for_status()

for model in sorted(response.json()["data"], key=lambda m: m["id"]):
    print(model["id"])