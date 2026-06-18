import sqlite3
from pathlib import Path

from app.config import Config


def get_connection():
    Config.DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(Config.DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS articles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                link TEXT UNIQUE NOT NULL,
                source TEXT,
                raw_text TEXT,
                ai_summary TEXT,
                published TEXT,
                created_at TEXT DEFAULT (datetime('now'))
            )
            """
        )
        conn.commit()


def save_article(article: dict) -> int | None:
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT OR IGNORE INTO articles
                (title, link, source, raw_text, published)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                article.get("title", "").strip(),
                article.get("link", "").strip(),
                article.get("source", "").strip(),
                article.get("raw_text", "").strip(),
                article.get("published", "").strip(),
            ),
        )
        conn.commit()
        return cur.lastrowid or None


def get_articles(limit: int = 30) -> list[sqlite3.Row]:
    with get_connection() as conn:
        return conn.execute(
            """
            SELECT *
            FROM articles
            ORDER BY created_at DESC, id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()


def get_article(article_id: int) -> sqlite3.Row | None:
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM articles WHERE id = ?",
            (article_id,),
        ).fetchone()


def update_summary(article_id: int, summary: str) -> None:
    with get_connection() as conn:
        conn.execute(
            "UPDATE articles SET ai_summary = ? WHERE id = ?",
            (summary, article_id),
        )
        conn.commit()
