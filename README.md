# Dynamic MCP Agent Platform

Production-oriented modular-monolith foundation for a LangGraph agent that dynamically discovers and invokes tools from registered MCP servers.

## Phase 0 status

Included:

- Python 3.13 project configuration
- FastAPI application factory and liveness endpoint
- Pydantic settings
- PostgreSQL Docker Compose service
- Ruff, mypy, pytest, coverage, and pre-commit configuration
- Initial GitHub Actions CI workflow
- Architecture documentation and ADRs
- Production-style module boundaries

Not implemented yet:

- Database models and migrations
- MCP connection management and tool discovery
- Tool registry and policy engine
- LangGraph orchestration
- Authentication and approval workflow

## Local setup

```bash
cp .env.example .env
uv sync --group dev
docker compose up -d postgres
uv run uvicorn dynamic_mcp_platform.main:create_app --factory --reload
```

Open:

- API docs: http://localhost:8000/docs
- Liveness: http://localhost:8000/health/live

## Quality commands

```bash
uv run ruff format --check .
uv run ruff check .
uv run mypy src
uv run pytest
```

See `docs/architecture/overview.md` for the full Phase 0 architecture baseline.
