from flask import Flask, render_template
from app.models import get_all_categories, get_news_by_category

app = Flask(__name__, template_folder='../templates')

@app.route('/')
def index():
    categories = get_all_categories()
    return render_template('index.html', categories=categories)

@app.route('/category/<slug>')
def category(slug):
    categories = get_news_by_category()
    news = get_news_by_category(slug)
    current = next((c for c in categories if c[2] == slug), None)
    return render_template('category.html',
                           categories=categories,
                           news=news,
                           current=current)

if __name__ == '__main__':
    app.run(debug=True)