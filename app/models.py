from app.db import get_connection

def get_all_categories():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT id, name, slug, icon FROM categories ORDER BY name;")
    rows = cursor.fetchall()
    cursor.close()
    connection.close()
    return rows

def save_news(title, content, url, image_url, published_at, category_id, source_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO news(title, content, url, image_url, published_at, category_id, source_id)
        VALUES(%s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (url) DO NOTHING
        RETURNING id;
    """, (title, content, url, image_url, published_at, category_id, source_id))

    result = cursor.fetchone()
    conn.commit()
    cursor.close()
    conn.close()
    return result[0] if result else None

def get_news_by_category(slug, limit=20):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(""" 
    SELECT n.id, n.title, n.url, n.image_url, n.published_at, 
           s.summary_text
    FROM news n 
    LEFT JOIN summaries s ON s.news_id = n.id 
    JOIN categories c ON c.id = n.category_id
    WHERE c.slug = %s
    ORDER BY n.published_at DESC
    LIMIT %s;
    """, (slug, limit))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def save_summary(news_id, summary_text, model_used="groq"):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO summaries (news_id, summary_text, model_used)
        VALUES (%s, %s, %s)
        ON CONFLICT DO NOTHING;
    """, (news_id, summary_text, model_used))
    conn.commit()
    cursor.close()
    conn.close()