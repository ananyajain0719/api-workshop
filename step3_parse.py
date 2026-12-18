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
data = response.json()

print(f"Total results: {data['totalResults']}\n")

for i, article in enumerate(data["articles"], start=1):
    print(f"{i}. {article['title']}")
    print(f"   Source: {article['source']['name']}")
    print(f"   Link:   {article['url']}\n")
