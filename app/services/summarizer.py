from app.config import Config
from app.services.openrouter_client import summarize_openrouter


def summarize(text: str) -> dict:
    if not text or not text.strip():
        return {
            "summary": "Нет текста для суммаризации.",
            "provider": "none",
        }

    try:
        result = summarize_openrouter(
            text=text,
            api_key=Config.OPENROUTER_API_KEY,
            model=Config.OPENROUTER_MODEL,
        )
        return {
            "summary": result,
            "provider": "openrouter",
            "model": Config.OPENROUTER_MODEL,
        }
    except Exception as exc:
        return {
            "summary": f"Не удалось суммаризировать через OpenRouter: {exc}",
            "provider": "error",
            "model": Config.OPENROUTER_MODEL,
        }
