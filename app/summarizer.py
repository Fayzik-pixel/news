import os
from groq import Groq
from dotenv import load_dotenv
from app.models import save_summary

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def summarize_news(news_id, text):
    if not text or len(text) < 50:
        return None

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": "Ты помощник который делает краткое изложение новостей на русском языке. Пиши кратко — 2-3 предложения."
                },
                {
                    "role": "user",
                    "content": f"Сделай краткое изложение этой новости:\n\n{text}"
                }
            ],
            max_tokens=300,
        )
        summary = response.choices[0].message.content
        save_summary(news_id, summary, model_used="llama3-8b-8192")
        print(f"Резюме создано для новости {news_id}")
        return summary

    except Exception as e:
        print(f"Ошибка Groq: {e}")
        return None