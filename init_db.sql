CREATE TABLE categories (
    id   SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    slug VARCHAR(50)  NOT NULL UNIQUE,
    icon VARCHAR(10)
);

CREATE TABLE sources (
    id       SERIAL PRIMARY KEY,
    name     VARCHAR(200) NOT NULL,
    url      VARCHAR(500),
    country  VARCHAR(10),
    language VARCHAR(10)
);

CREATE TABLE news (
    id           SERIAL PRIMARY KEY,
    category_id  INTEGER REFERENCES categories(id),
    source_id    INTEGER REFERENCES sources(id),
    title        VARCHAR(500) NOT NULL,
    content      TEXT,
    url          VARCHAR(1000) UNIQUE,
    image_url    VARCHAR(1000),
    published_at TIMESTAMP,
    fetched_at   TIMESTAMP DEFAULT NOW()
);

CREATE TABLE summaries (
    id           SERIAL PRIMARY KEY,
    news_id      INTEGER REFERENCES news(id) ON DELETE CASCADE,
    summary_text TEXT NOT NULL,
    model_used   VARCHAR(100),
    created_at   TIMESTAMP DEFAULT NOW()
);


INSERT INTO categories (name, slug, icon) VALUES
('Политика',   'politics', '🏛️'),
('Спорт',      'sport',    '⚽'),
('Наука',      'science',  '🔬'),
('Технологии', 'tech',     '💻'),
('Война',      'war',      '⚔️'),
('Кино',       'cinema',   '🎬'),
('Экономика',  'economy',  '📈');

select * from categories;

