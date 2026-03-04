import httpx
from typing import Optional
from config import APIFY_TOKEN, APIFY_MAX_REVIEWS, APIFY_URL


async def scrape_google_maps(business: str, location: Optional[str] = "") -> dict:
    """
    Calls Apify Google Maps Scraper synchronously and returns the first result.
    """
    search_string = f"{business}, {location}".strip(", ") if location else business

    payload = {
        "searchStringsArray": [search_string],
        "maxCrawledPlacesPerSearch": 1,
        "maxReviews": APIFY_MAX_REVIEWS,
        "language": "en",
    }

    async with httpx.AsyncClient(timeout=180.0) as client:
        response = await client.post(
            APIFY_URL,
            params={"token": APIFY_TOKEN},
            json=payload,
        )
        response.raise_for_status()
        data = response.json()

    if not data or not isinstance(data, list) or len(data) == 0:
        raise ValueError("Apify returned no results for the given business/location.")

    return data[0]