from datetime import datetime, timezone
from typing import Any


def normalize_and_score(place: dict) -> dict:
    """
    Accepts raw Apify place data and returns scored audit dict.
    """

    # ── BUSINESS DETAILS ──────────────────────────────────
    address_present = bool(place.get("street") and place.get("city"))
    phone_present   = bool(place.get("phone"))
    website_present = bool(place.get("website"))
    opening_hours   = place.get("openingHours") or []
    hours_present   = bool(opening_hours and len(opening_hours) > 0)
    claimed_status  = True  # Apify doesn't expose this; default True like n8n
    images          = place.get("images") or []
    photos_present  = bool(
        place.get("imageUrl")
        or len(images) > 0
        or (place.get("imagesCount") or 0) > 0
    )
    photos_count = (
        place.get("imagesCount")
        or len(images)
        or (1 if place.get("imageUrl") else 0)
    )

    # ── REPUTATION METRICS ────────────────────────────────
    total_reviews  = place.get("reviewsCount") or 0
    average_rating = round((place.get("totalScore") or 0) * 10) / 10
    reviews        = place.get("reviews") or []

    positive_reviews = sum(1 for r in reviews if (r.get("stars") or 0) >= 4)
    negative_reviews = sum(1 for r in reviews if (r.get("stars") or 0) <= 2)
    reply_count      = sum(1 for r in reviews if r.get("responseFromOwnerText"))
    reply_rate       = (
        round((reply_count / total_reviews) * 100) if total_reviews > 0 else 0
    )

    # ── RATING DISTRIBUTION ───────────────────────────────
    dist = place.get("reviewsDistribution")
    if dist:
        rating_distribution = [
            dist.get("oneStar",   0),
            dist.get("twoStar",   0),
            dist.get("threeStar", 0),
            dist.get("fourStar",  0),
            dist.get("fiveStar",  0),
        ]
    else:
        rating_distribution = [
            sum(1 for r in reviews if r.get("stars") == star)
            for star in range(1, 6)
        ]

    # ── BUSINESS INFO SCORE (0–100) ───────────────────────
    business_info_score = 0
    if address_present: business_info_score += 25
    if phone_present:   business_info_score += 25
    if website_present: business_info_score += 25
    if hours_present:   business_info_score += 25

    # ── GOOGLE PROFILE SCORE (0–100) ─────────────────────
    profile_score = 0
    if claimed_status:  profile_score += 40
    if photos_present:  profile_score += 30
    if hours_present:   profile_score += 30

    # ── REPUTATION SCORE (0–100) ──────────────────────────
    reputation_score = 20
    if   average_rating >= 4.5: reputation_score = 100
    elif average_rating >= 4.0: reputation_score = 80
    elif average_rating >= 3.5: reputation_score = 60
    elif average_rating >= 3.0: reputation_score = 40
    if reply_rate > 50:
        reputation_score = min(100, reputation_score + 10)

    # ── ENGAGEMENT SCORE (0–100) ──────────────────────────
    engagement_score = 10
    if   reply_rate >= 70: engagement_score = 100
    elif reply_rate >= 40: engagement_score = 70
    elif reply_rate >= 10: engagement_score = 40

    # ── OVERALL SCORE ─────────────────────────────────────
    overall_score = round(
        (business_info_score * 0.25) +
        (profile_score       * 0.25) +
        (reputation_score    * 0.30) +
        (engagement_score    * 0.20)
    )

    # ── SCORE LABEL ───────────────────────────────────────
    if   overall_score <= 20: score_label = "Worse"
    elif overall_score <= 40: score_label = "Bad"
    elif overall_score <= 60: score_label = "Average"
    elif overall_score <= 80: score_label = "Good"
    else:                     score_label = "Excellent"

    # ── ADDRESS STRING ────────────────────────────────────
    address_parts = [
        place.get("street", ""),
        place.get("city",   ""),
        place.get("state",  ""),
    ]
    address = ", ".join(p for p in address_parts if p).strip(", ")

    # ── COORDINATES ───────────────────────────────────────
    location = place.get("location") or {}
    coordinates = {
        "lat": location.get("lat"),
        "lng": location.get("lng"),
    }

    return {
        # Flat fields
        "name":                place.get("title", ""),
        "address":             address,
        "phone":               f"'{place['phone']}" if place.get("phone") else "",
        "website":             place.get("website", ""),
        "category":            place.get("categoryName", ""),
        "address_present":     address_present,
        "phone_present":       phone_present,
        "website_present":     website_present,
        "photos_present":      photos_present,
        "hours_present":       hours_present,
        "ratingDistribution":  rating_distribution,
        "average_rating":      average_rating,
        "total_reviews":       total_reviews,
        "positive_reviews":    positive_reviews,
        "negative_reviews":    negative_reviews,
        "reply_rate":          reply_rate,
        "reply_count":         reply_count,
        "business_info_score": business_info_score,
        "profile_score":       profile_score,
        "reputation_score":    reputation_score,
        "engagement_score":    engagement_score,
        "overall_score":       overall_score,
        "score_label":         score_label,
        "photos_count":        photos_count,
        "claimed_status":      claimed_status,
        "audit_date":          datetime.now(timezone.utc).isoformat(),
        # AI fields (filled later)
        "ai_intro":            "",
        "ai_strengths":        [],
        "ai_weaknesses":       [],
        "ai_critical":         [],
        "ai_recommendations":  [],
        # Meta (nested for frontend)
        "meta": {
            "hours_present":       hours_present,
            "address_present":     address_present,
            "phone_present":       phone_present,
            "website_present":     website_present,
            "photos_present":      photos_present,
            "ratingDistribution":  rating_distribution,
            "coordinates":         coordinates,
        },
    }