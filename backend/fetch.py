import requests
import os
API_KEY = os.getenv("NEWS_API_KEY")

SOURCES = {
    "bbc-news": "BBC News",
    "cnn": "CNN",
    "fox-news": "Fox News",
    "reuters": "Reuters",
    "the-verge": "The Verge",
    "associated-press": "Associated Press",
    "msnbc": "MSNBC",
    "the-washington-post": "Washington Post",
}

def get_headlines(source_id):
    url = f"https://newsapi.org/v2/top-headlines?sources={source_id}&pageSize=10&apiKey={API_KEY}"
    res = requests.get(url).json()
    articles = res.get("articles", [])
    return [a["title"] for a in articles if a.get("title") and a["title"] != "[Removed]"]