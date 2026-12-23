.PHONY: install format lint type test check dev up down logs

install:
	uv sync --group dev
	uv run pre-commit install

format:
	uv run ruff format .
	uv run ruff check --fix .

lint:
	uv run ruff format --check .
	uv run ruff check .

type:
	uv run mypy src

test:
	uv run pytest

check: lint type test

dev:
	uv run uvicorn dynamic_mcp_platform.main:create_app --factory --reload

up:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f api postgres
