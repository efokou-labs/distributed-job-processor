# distributed-job-processor

Small production-shaped job system: API → Redpanda (Kafka API) → workers → PostgreSQL, with retries, a dead-letter path, idempotency, and correlation IDs.

## Architecture

```text
Client -> API -> Redpanda topic jobs
                    |
                    +--> worker pool (idempotent handler)
                    |
                    +--> DLQ after bounded retries
                    |
                    v
                 PostgreSQL (job_id, correlation_id, created_at, attempt, status)
                 Redis (optional lease)
```

OpenTelemetry traces the path API → queue → worker → database.

## Verify

```bash
make verify
```

Local stack:

```bash
docker compose up --build
```

Worker-failure recovery is documented in [docs/worker-failure.md](docs/worker-failure.md).

This workload is deployed onto kind via [kubernetes-gitops](https://github.com/efokou-labs/kubernetes-gitops).

## License

The source code for this project is licensed under the MIT License. Personal content, including my resume, photographs, written content, branding, and other identifying materials, is not covered by this license and may not be reused without permission.

See [LICENSE](LICENSE).

