import os
import requests

BASE_URL = "https://newsapi.org/v2"
ENDPOINT = "/top-headlines"
API_KEY = os.environ.get("NEWSAPI_KEY")


def get_headlines(country="us", category="technology", page_size=5, api_key=API_KEY):
    response = requests.get(
        BASE_URL + ENDPOINT,
        params={"country": country, "category": category, "pageSize": page_size},
        headers={"X-Api-Key": api_key},
        timeout=10,
    )

    if response.status_code != 200:
        error = response.json()
        print(f"Request failed ({response.status_code})")
        print(f"  code:    {error.get('code')}")
        print(f"  message: {error.get('message')}")
        return []

    return response.json()["articles"]


def show(articles):
    for i, article in enumerate(articles, start=1):
        print(f"{i}. {article['title']}")
        print(f"   Source: {article['source']['name']}")
        print(f"   Link:   {article['url']}\n")


if __name__ == "__main__":
    print("--- Good request ---")
    show(get_headlines())

    print("--- Bad key ---")
    show(get_headlines(api_key="not_a_real_key"))

    print("--- Bad param ---")
    show(get_headlines(country="zz"))
