from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import audit
from config import FRONTEND_URL

app = FastAPI(
    title="Marketing Audit API",
    description="Automated Google Business Profile audit using Apify + Groq",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL] if FRONTEND_URL != "*" else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(audit.router, prefix="/api", tags=["Audit"])


@app.get("/")
def health():
    return {"status": "ok", "message": "Marketing Audit API is running"}