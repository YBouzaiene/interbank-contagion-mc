.PHONY: setup build test lint format typecheck bench report

setup:      ## create the environment, build the extension, install the git hooks
	uv sync
	uv run pre-commit install

build:      ## rebuild the C++ extension
	uv sync --reinstall-package interbank-contagion-mc

test:
	uv run pytest --cov --cov-report=term-missing

lint:
	uv run ruff check .
	uv run ruff format --check .

format:
	uv run ruff check --fix .
	uv run ruff format .

typecheck:
	uv run mypy

bench:
	@echo "No benchmarks yet: they arrive with the C++ kernel (milestone M5)."

report:
	@echo "No report yet: figures and report are milestone M7."
