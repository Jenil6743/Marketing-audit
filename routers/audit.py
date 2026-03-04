from fastapi import APIRouter, BackgroundTasks, HTTPException
from models.schemas import AuditRequest, AuditJobResponse, AuditStatusResponse
from services import apify_service, scoring_service, groq_service, sheets_service, job_store

router = APIRouter()


# ── BACKGROUND WORKER ─────────────────────────────────────────────────────────
async def run_audit(job_id: str, business: str, location: str):
    """
    Full pipeline:
    1. Scrape Apify
    2. Normalize + Score
    3. Groq AI Summary
    4. Append to Google Sheets
    5. Mark job complete
    """
    job_store.set_running(job_id)

    try:
        # Step 1 — Apify scrape
        place = await apify_service.scrape_google_maps(business, location)

        # Step 2 — Normalize & score (exact n8n JS port)
        audit_data = scoring_service.normalize_and_score(place)

        # Step 3 — Groq AI summary
        ai_summary = await groq_service.generate_ai_summary(audit_data)

        # Merge AI summary into audit_data (mirrors n8n JS node 2)
        audit_data.update({
            "ai_intro":           ai_summary.get("ai_intro",           ""),
            "ai_strengths":       ai_summary.get("ai_strengths",       []),
            "ai_weaknesses":      ai_summary.get("ai_weaknesses",      []),
            "ai_critical":        ai_summary.get("ai_critical",        []),
            "ai_recommendations": ai_summary.get("ai_recommendations", []),
        })
        # Also embed AI into meta for frontend
        audit_data["meta"].update({
            "ai_intro":           audit_data["ai_intro"],
            "ai_strengths":       audit_data["ai_strengths"],
            "ai_weaknesses":      audit_data["ai_weaknesses"],
            "ai_critical":        audit_data["ai_critical"],
            "ai_recommendations": audit_data["ai_recommendations"],
        })

        # Step 4 — Google Sheets (non-blocking failure)
        await sheets_service.append_to_sheet(audit_data)

        # Step 5 — Mark complete
        job_store.set_completed(job_id, audit_data)

    except Exception as e:
        job_store.set_failed(job_id, str(e))


# ── ENDPOINTS ─────────────────────────────────────────────────────────────────

@router.post("/audit", response_model=AuditJobResponse, status_code=202)
async def start_audit(request: AuditRequest, background_tasks: BackgroundTasks):
    """
    Accepts business + location, kicks off background audit, returns job_id.
    Poll GET /api/audit/status/{job_id} for results.
    """
    job_id = job_store.create_job()
    background_tasks.add_task(
        run_audit,
        job_id,
        request.business,
        request.location or "",
    )
    return AuditJobResponse(
        job_id=job_id,
        status="pending",
        message="Audit started. Poll /api/audit/status/{job_id} for results.",
    )


@router.get("/audit/status/{job_id}", response_model=AuditStatusResponse)
async def get_audit_status(job_id: str):
    """
    Returns current status of an audit job.
    status: pending | running | completed | failed
    """
    job = job_store.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail=f"Job '{job_id}' not found.")

    return AuditStatusResponse(
        job_id=job_id,
        status=job["status"],
        result=job["result"],
        error=job["error"],
    )


@router.post("/audit/sync", summary="Synchronous audit (blocks until complete)")
async def run_audit_sync(request: AuditRequest):
    """
    Runs the full audit synchronously and returns the result directly.
    Useful for testing. May timeout on slow connections.
    """
    try:
        place = await apify_service.scrape_google_maps(
            request.business, request.location or ""
        )
        audit_data = scoring_service.normalize_and_score(place)
        ai_summary = await groq_service.generate_ai_summary(audit_data)

        audit_data.update({
            "ai_intro":           ai_summary.get("ai_intro",           ""),
            "ai_strengths":       ai_summary.get("ai_strengths",       []),
            "ai_weaknesses":      ai_summary.get("ai_weaknesses",      []),
            "ai_critical":        ai_summary.get("ai_critical",        []),
            "ai_recommendations": ai_summary.get("ai_recommendations", []),
        })
        audit_data["meta"].update({
            "ai_intro":           audit_data["ai_intro"],
            "ai_strengths":       audit_data["ai_strengths"],
            "ai_weaknesses":      audit_data["ai_weaknesses"],
            "ai_critical":        audit_data["ai_critical"],
            "ai_recommendations": audit_data["ai_recommendations"],
        })

        await sheets_service.append_to_sheet(audit_data)
        return audit_data

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))