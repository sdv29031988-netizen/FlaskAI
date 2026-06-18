import requests


def summarize_openrouter(text: str, api_key: str, model: str) -> str:
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY is empty")

    prompt = (
        "Сделай краткое резюме новости на русском языке. "
        "Ответь 3-5 предложениями, без списков и без выдумывания фактов.\n\n"
        f"{text[:6000]}"
    )

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:5000",
            "X-Title": "Flask News AI",
        },
        json={
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": "Ты аккуратный помощник, который кратко пересказывает новости на русском.",
                },
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.2,
        },
        timeout=60,
    )
    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"].strip()
