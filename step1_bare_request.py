import requests

BASE_URL = "https://newsapi.org/v2"
ENDPOINT = "/top-headlines"

params = {
    "country": "us",
    "category": "technology",
    "pageSize": 5,
}

response = requests.get(BASE_URL + ENDPOINT, params=params)

print("Status code:", response.status_code)
print(response.text)
