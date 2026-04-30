import requests
from config import NEWS_API_KEY


def get_news():
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"
    data = requests.get(url).json()

    headlines = []
    for article in data['articles'][:5]:
        headlines.append(article['title'])

    return headlines
