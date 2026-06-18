# FlaskAI

Flask News AI is a small Flask app that loads news from RSS feeds, stores articles in SQLite, and creates short Russian summaries through OpenRouter.

## Features

- RSS parsing with `feedparser`
- Article text extraction with `requests` and `BeautifulSoup`
- SQLite article cache
- OpenRouter AI summaries
- Simple Flask web UI

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Fill `.env`:

```env
OPENROUTER_API_KEY=your_key_here
OPENROUTER_MODEL=openai/gpt-oss-120b
FLASK_SECRET_KEY=change-me
```

## Run

```powershell
python run.py
```

Open http://127.0.0.1:5000
