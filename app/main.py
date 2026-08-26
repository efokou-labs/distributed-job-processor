from uuid import uuid4

from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.processor import MAX_ATTEMPTS, next_status

app = FastAPI(title="distributed-job-processor")


class EnqueueRequest(BaseModel):
    payload: str
    correlation_id: str | None = None


class EnqueueResponse(BaseModel):
    job_id: str
    correlation_id: str
    status: str
    attempt: int = 0
    max_attempts: int = MAX_ATTEMPTS


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/readyz")
def readyz():
    return {"status": "ready"}


@app.post("/jobs", response_model=EnqueueResponse)
def enqueue(req: EnqueueRequest):
    correlation_id = req.correlation_id or str(uuid4())
    job_id = str(uuid4())
    return EnqueueResponse(
        job_id=job_id,
        correlation_id=correlation_id,
        status="pending",
    )


class RetryRequest(BaseModel):
    attempt: int = Field(ge=0)
    ok: bool = False


@app.post("/internal/retry")
def retry(req: RetryRequest):
    status, new_attempt = next_status(req.attempt, req.ok)
    return {"status": status, "attempt": new_attempt}
