import os
import requests

BASE_URL = "https://newsapi.org/v2"
ENDPOINT = "/top-headlines"
API_KEY = os.environ.get("NEWSAPI_KEY")

params = {
    "country": "us",
    "category": "technology",
    "pageSize": 5,
}

headers = {
    "X-Api-Key": API_KEY,
}

response = requests.get(BASE_URL + ENDPOINT, params=params, headers=headers)

print("Status code:", response.status_code)
print(response.json())
