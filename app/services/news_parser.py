import json

import feedparser
import requests
from bs4 import BeautifulSoup

from app.config import Config


def load_feeds() -> list[dict]:
    if not Config.FEEDS_PATH.exists():
        return []

    data = json.loads(Config.FEEDS_PATH.read_text(encoding="utf-8"))
    return data.get("feeds", [])


def fetch_feed(feed: dict, limit: int = 10) -> list[dict]:
    parsed = feedparser.parse(feed["url"])
    articles = []

    for entry in parsed.entries[:limit]:
        title = entry.get("title", "").strip()
        link = entry.get("link", "").strip()

        if not title or not link:
            continue

        rss_summary = BeautifulSoup(entry.get("summary", ""), "lxml").get_text(" ", strip=True)

        articles.append(
            {
                "title": title,
                "link": link,
                "source": feed.get("name", ""),
                "published": entry.get("published", ""),
                "raw_text": rss_summary,
            }
        )

    return articles


def extract_article_text(url: str, fallback: str = "", max_chars: int = 5000) -> str:
    try:
        response = requests.get(
            url,
            timeout=12,
            headers={"User-Agent": "FlaskNewsAI/1.0"},
        )
        response.raise_for_status()
    except requests.RequestException:
        return fallback[:max_chars]

    soup = BeautifulSoup(response.text, "lxml")

    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    article = soup.find("article")
    if article:
        text = article.get_text(" ", strip=True)
    else:
        paragraphs = soup.find_all("p")
        text = " ".join(p.get_text(" ", strip=True) for p in paragraphs)

    text = " ".join(text.split())
    return (text or fallback)[:max_chars]


def fetch_all_feeds(limit_per_feed: int = 8) -> list[dict]:
    all_articles = []

    for feed in load_feeds():
        for article in fetch_feed(feed, limit=limit_per_feed):
            article["raw_text"] = extract_article_text(
                article["link"],
                fallback=article["raw_text"],
            )
            all_articles.append(article)

    return all_articles
