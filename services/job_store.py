import uuid
from typing import Dict, Any, Optional
from datetime import datetime, timezone

# Job statuses
PENDING   = "pending"
RUNNING   = "running"
COMPLETED = "completed"
FAILED    = "failed"

# In-memory store
_jobs: Dict[str, Dict[str, Any]] = {}


def create_job() -> str:
    job_id = str(uuid.uuid4())
    _jobs[job_id] = {
        "status":     PENDING,
        "result":     None,
        "error":      None,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    return job_id


def set_running(job_id: str):
    if job_id in _jobs:
        _jobs[job_id]["status"] = RUNNING


def set_completed(job_id: str, result: dict):
    if job_id in _jobs:
        _jobs[job_id]["status"] = COMPLETED
        _jobs[job_id]["result"] = result


def set_failed(job_id: str, error: str):
    if job_id in _jobs:
        _jobs[job_id]["status"] = FAILED
        _jobs[job_id]["error"]  = error


def get_job(job_id: str) -> Optional[Dict[str, Any]]:
    return _jobs.get(job_id)