from app.db import get_connection
from app.fetcher import fetch_news
from app.summarizer import summarize_news
from app.models import get_all_categories, get_news_by_category

def fetch_all_news():
    print("Скачиваем новости...\n")
    categories = get_all_categories()
    for cat in categories:
        cat_id, name, slug, icon = cat
        print(f"{icon} {name}...")
        fetch_news(category_id=cat_id, slug=slug, limit=5)
    print("\nГотово!")

def summarize_all():
    print("Создаём краткие изложения...\n")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT n.id, n.content FROM news n
        LEFT JOIN summaries s ON s.news_id = n.id
        WHERE s.id IS NULL AND n.content IS NOT NULL
        LIMIT 20;
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    for news_id, content in rows:
        summarize_news(news_id, content)

    print("\nГотово!")

if __name__ == "__main__":
    print("=== News Digest ===\n")
    print("1. Скачать новости")
    print("2. Создать краткие изложения")
    print("3. Выход")

    choice = input("\nВыбери действие: ")

    if choice == "1":
        fetch_all_news()
    elif choice == "2":
        summarize_all()
    elif choice == "3":
        print("Пока!")
    else:
        print("Неверный выбор")