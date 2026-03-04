from pydantic import BaseModel
from typing import Optional, List, Any


# ── REQUEST ───────────────────────────────────────────────
class AuditRequest(BaseModel):
    business: str
    location: Optional[str] = ""


# ── SUB-MODELS ────────────────────────────────────────────
class Coordinates(BaseModel):
    lat: Optional[float] = None
    lng: Optional[float] = None


class MetaData(BaseModel):
    hours_present: bool
    address_present: bool
    phone_present: bool
    website_present: bool
    photos_present: bool
    ratingDistribution: List[int]
    coordinates: Coordinates
    ai_intro: str = ""
    ai_strengths: List[str] = []
    ai_weaknesses: List[str] = []
    ai_critical: List[str] = []
    ai_recommendations: List[str] = []


class AuditResult(BaseModel):
    # Flat fields (for Google Sheets)
    name: str
    address: str
    phone: str
    website: str
    category: str
    address_present: bool
    phone_present: bool
    website_present: bool
    photos_present: bool
    hours_present: bool
    ratingDistribution: List[int]
    average_rating: float
    total_reviews: int
    positive_reviews: int
    negative_reviews: int
    reply_rate: int
    reply_count: int
    business_info_score: int
    profile_score: int
    reputation_score: int
    engagement_score: int
    overall_score: int
    score_label: str
    photos_count: int
    claimed_status: bool
    audit_date: str

    # AI fields
    ai_intro: str
    ai_strengths: List[str]
    ai_weaknesses: List[str]
    ai_critical: List[str]
    ai_recommendations: List[str]

    # Nested meta (for frontend)
    meta: MetaData


# ── POLLING RESPONSE ──────────────────────────────────────
class AuditJobResponse(BaseModel):
    job_id: str
    status: str
    message: str


class AuditStatusResponse(BaseModel):
    job_id: str
    status: str           # pending | running | completed | failed
    result: Optional[AuditResult] = None
    error: Optional[str] = None