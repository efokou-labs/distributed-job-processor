"""Worker entrypoint. Compose runs this as a separate process."""

import time

from app.processor import apply_once, next_status


def main() -> None:
    seen: set[str] = set()
    while True:
        # Placeholder loop; docker compose wires Redpanda in later iterations.
        time.sleep(5)
        apply_once(seen, "warmup")
        next_status(0, True)


if __name__ == "__main__":
    main()
