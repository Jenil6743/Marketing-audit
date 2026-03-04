import httpx
import json
from config import GROQ_API_KEY, GROQ_MODEL, GROQ_URL


def build_prompt(data: dict) -> str:
    return (
        "Summarize this marketing audit in JSON only. No extra text. No markdown. "
        'Return exactly this structure: {"ai_intro": "string", "ai_strengths": ["string"], '
        '"ai_weaknesses": ["string"], "ai_critical": ["string"], "ai_recommendations": ["string"]}.\n\n'
        "Rules:\n"
        "- ai_intro must be 2-3 sentences summarizing overall performance\n"
        "- ai_strengths must have 3-5 items, always explicitly mention photos count, rating, "
        "review volume, and claimed status if positive\n"
        "- ai_weaknesses must have 2-4 items, always explicitly mention reply rate and any missing info\n"
        "- ai_critical must list urgent issues only, return empty array [] if none\n"
        "- ai_recommendations must have 3-5 actionable steps ranked by priority\n\n"
        f"Business: {data.get('name')}, "
        f"Category: {data.get('category')}, "
        f"Location: {data.get('address')}, "
        f"Rating: {data.get('average_rating')}/5.0, "
        f"Total Reviews: {data.get('total_reviews')}, "
        f"Positive Reviews: {data.get('positive_reviews')}, "
        f"Negative Reviews: {data.get('negative_reviews')}, "
        f"Reply Rate: {data.get('reply_rate')}%, "
        f"Photos on Profile: {data.get('photos_count')}, "
        f"Profile Claimed: {data.get('claimed_status')}, "
        f"Business Info Score: {data.get('business_info_score')}/100, "
        f"Profile Score: {data.get('profile_score')}/100, "
        f"Reputation Score: {data.get('reputation_score')}/100, "
        f"Engagement Score: {data.get('engagement_score')}/100, "
        f"Overall Score: {data.get('overall_score')}/100, "
        f"Score Label: {data.get('score_label')}"
    )


async def generate_ai_summary(data: dict) -> dict:
    """
    Calls Groq llama-3.3-70b-versatile and returns parsed AI summary fields.
    Falls back to empty values on any error.
    """
    fallback = {
        "ai_intro":            "AI summary unavailable.",
        "ai_strengths":        [],
        "ai_weaknesses":       [],
        "ai_critical":         [],
        "ai_recommendations":  [],
    }

    if not GROQ_API_KEY:
        return fallback

    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "user", "content": build_prompt(data)}
        ],
    }

    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                GROQ_URL,
                headers={
                    "Authorization": f"Bearer {GROQ_API_KEY}",
                    "Content-Type":  "application/json",
                },
                json=payload,
            )
            response.raise_for_status()
            result = response.json()

        ai_text = result["choices"][0]["message"]["content"] or "{}"
        cleaned = ai_text.replace("```json", "").replace("```", "").strip()
        return json.loads(cleaned)

    except Exception as e:
        print(f"[Groq] Error: {e}")
        return fallback