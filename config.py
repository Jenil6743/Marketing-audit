import os
from dotenv import load_dotenv

load_dotenv()

# ── APIFY ─────────────────────────────────────────────────
APIFY_TOKEN       = os.getenv("APIFY_TOKEN", "")
APIFY_ACTOR_ID    = os.getenv("APIFY_ACTOR_ID", "compass~crawler-google-places")
APIFY_MAX_REVIEWS = int(os.getenv("APIFY_MAX_REVIEWS", "20"))
APIFY_URL         = f"https://api.apify.com/v2/acts/{APIFY_ACTOR_ID}/run-sync-get-dataset-items"

# ── GROQ ──────────────────────────────────────────────────
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL   = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
GROQ_URL     = "https://api.groq.com/openai/v1/chat/completions"

# ── GOOGLE SHEETS ─────────────────────────────────────────
GOOGLE_SHEETS_CREDENTIALS_FILE = os.getenv("GOOGLE_SHEETS_CREDENTIALS_FILE", "credentials.json")
GOOGLE_SHEETS_CREDENTIALS_JSON = os.getenv("GOOGLE_SHEETS_CREDENTIALS_JSON", "")
GOOGLE_SHEETS_ID               = os.getenv("GOOGLE_SHEETS_ID", "")
GOOGLE_SHEETS_TAB              = os.getenv("GOOGLE_SHEETS_TAB", "Audits")

GOOGLE_SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

SHEETS_HEADERS = [
    "Business Name", "Address", "Phone", "Website", "Category",
    "Rating", "Review Count", "Positive Reviews", "Negative Reviews",
    "Reply Rate", "Reply Count", "Business Info Score", "Profile Score",
    "Reputation Score", "Engagement Score", "Overall Score", "Score Label",
    "Photos Count", "Claimed Status", "Audit Date",
]

# ── SERVER ────────────────────────────────────────────────
PORT         = int(os.getenv("PORT", "8000"))
FRONTEND_URL = os.getenv("FRONTEND_URL", "*")