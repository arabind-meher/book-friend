.PHONY: help sync up down lint format test check

help: ## List targets
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F ':.*## ' '{printf "  %-8s %s\n", $$1, $$2}'

sync: ## Install all workspace packages
	uv sync --all-packages

up: ## Start Postgres and Redis
	docker compose up -d

down: ## Stop containers (data volumes kept)
	docker compose down

lint: ## Check lint and formatting (same as CI)
	uv run ruff check .
	uv run ruff format --check .

format: ## Auto-fix lint and format code
	uv run ruff check --fix .
	uv run ruff format .

test: ## Run all tests (needs `make up` for DB tests)
	uv run pytest

check: lint test ## Lint + tests, run before committing
