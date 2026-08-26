from app.processor import MAX_ATTEMPTS, apply_once, next_status


def test_success_on_first_try():
    status, attempt = next_status(0, True)
    assert status == "succeeded"
    assert attempt == 1


def test_retries_then_dlq():
    status, attempt = next_status(0, False)
    assert status == "pending"
    status, attempt = next_status(attempt, False)
    assert status == "pending"
    status, attempt = next_status(attempt, False)
    assert status == "dead_letter"
    assert attempt == MAX_ATTEMPTS


def test_idempotent_side_effect():
    seen: set[str] = set()
    assert apply_once(seen, "job-1") is True
    assert apply_once(seen, "job-1") is False
