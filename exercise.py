# YOUR TURN
# Task: search for news on a topic you like using the /everything endpoint.
# Open the NewsAPI docs for /everything and find: q, language, sortBy, pageSize.
# Print the title and source of 5 articles.
#
# Hint: this looks a lot like step4_errors.py. Only the endpoint and params change.

import os
import requests

BASE_URL = "https://newsapi.org/v2"
API_KEY = os.environ.get("NEWSAPI_KEY")


def search_news(query, page_size=5):
    response = requests.get(
        BASE_URL + "/TODO_endpoint",
        params={
            # TODO: add q, language, sortBy, pageSize
        },
        headers={"X-Api-Key": API_KEY},
        timeout=10,
    )

    # TODO: if the status code is not 200, print the error message and return []

    # TODO: return the list of articles from the JSON
    return []


if __name__ == "__main__":
    articles = search_news("artificial intelligence")
    for article in articles:
        print(article["title"], "|", article["source"]["name"])
