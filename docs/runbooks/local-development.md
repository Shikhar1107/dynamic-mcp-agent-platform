# Local Development Runbook

## Prerequisites

- Python 3.13
- uv
- Docker Desktop or Docker Engine with Compose

## Start locally

```bash
cp .env.example .env
uv sync --group dev
docker compose up -d postgres
uv run uvicorn dynamic_mcp_platform.main:create_app --factory --reload
```

## Validate

```bash
curl http://localhost:8000/health/live
uv run ruff format --check .
uv run ruff check .
uv run mypy src
uv run pytest
```

## Stop infrastructure

```bash
docker compose down
```

Use `docker compose down -v` only when intentionally deleting local PostgreSQL data.
