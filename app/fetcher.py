import requests
import os
from dotenv import load_dotenv
from app.models import save_news

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

CATEGORY_MAP = {
    "politics": "politics",
    "sport":    "sports",
    "science":  "science",
    "tech":     "technology",
    "war" :     "war",
    "cinema" :  "entertainment",
    "economy" : "business",
}

def fetch_news(category_id, slug, limit=10):
    query = CATEGORY_MAP.get(slug, slug)
    url = (
        f"https://newsapi.org/v2/everything"
        f"?q={query}"
        f"&language=en"
        f"&pageSize={limit}"
        f"&sortBy=publishedAt"
        f"&apiKey={NEWS_API_KEY}"
    )

    response = requests.get(url)
    data = response.json()

    if data.get("status") != "ok":
        print(f"Ошибка API: {data.get('message')}")
        return 0

    articles = data.get("articles", [])
    saved = 0

    for article in articles:
        title      = article.get("title", "")
        content    = article.get("content", "") or article.get("description", "")
        url        = article.get("url", "")
        image_url  = article.get("urlToImage", "")
        published  = article.get("publishedAt", "")

        if not title or not url:
            continue

        news_id = save_news(
            title        = title,
            content      = content,
            url          = url,
            image_url    = image_url,
            published_at = published,
            category_id  = category_id,
            source_id    = None
        )

        if news_id:
            saved += 1
            print(f"Сохранено: {title[:60]}...")

    print(f"\nВсего сохранено: {saved} новостей для '{slug}'")
    return saved

