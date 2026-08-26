"""Idempotent job processing with bounded retries and a DLQ."""

from __future__ import annotations

MAX_ATTEMPTS = 3


def next_status(current_attempt: int, handler_ok: bool) -> tuple[str, int]:
    attempt = current_attempt + 1
    if handler_ok:
        return "succeeded", attempt
    if attempt >= MAX_ATTEMPTS:
        return "dead_letter", attempt
    return "pending", attempt


def apply_once(seen_job_ids: set[str], job_id: str) -> bool:
    """Return True if this invocation should run the side effect."""
    if job_id in seen_job_ids:
        return False
    seen_job_ids.add(job_id)
    return True
