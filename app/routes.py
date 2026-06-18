from flask import Blueprint, jsonify, render_template

from app.db import repository as repo
from app.services import news_parser
from app.services.summarizer import summarize as summarize_text


bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    articles = repo.get_articles(limit=30)
    return render_template("index.html", articles=articles)


@bp.route("/api/health")
def health():
    return jsonify({"status": "ok"})


@bp.route("/api/fetch", methods=["POST"])
def fetch_news():
    articles = news_parser.fetch_all_feeds()
    saved = 0

    for article in articles:
        if repo.save_article(article):
            saved += 1

    return jsonify(
        {
            "status": "ok",
            "fetched": len(articles),
            "saved": saved,
        }
    )


@bp.route("/api/summarize/<int:article_id>", methods=["POST"])
def summarize(article_id: int):
    article = repo.get_article(article_id)

    if not article:
        return jsonify({"error": "Статья не найдена"}), 404

    source_text = article["raw_text"] or article["title"]
    result = summarize_text(source_text)

    if result["provider"] != "error":
        repo.update_summary(article_id, result["summary"])

    return jsonify(result)
