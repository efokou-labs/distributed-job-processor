# Worker failure and recovery

1. A worker dies mid-handler. The Redpanda offset is not committed.
2. Another worker redelivers the same `job_id`.
3. `apply_once` (unique `job_id` in PostgreSQL) skips a second side effect.
4. `attempt` increments. After three failures the message is written to the DLQ topic and `status=dead_letter`.
5. Replay from the DLQ is a manual, documented operation — never an automatic infinite loop.
