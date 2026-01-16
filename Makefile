.PHONY: help venv install dev lint format test gui cli clean

help:
	@echo "Targets:"
	@echo "  venv     - create virtualenv"
	@echo "  install  - install package"
	@echo "  dev      - install dev deps"
	@echo "  lint     - run ruff checks"
	@echo "  format   - run ruff formatter"
	@echo "  test     - run pytest"
	@echo "  gui      - launch GUI"
	@echo "  cli      - run CLI example"
	@echo "  clean    - remove caches/build artifacts"

venv:
	python -m venv .venv

install:
	pip install -e .

dev:
	pip install -e ".[dev]"

lint:
	ruff check .

format:
	ruff format .

test:
	pytest -q

gui:
	python -m basenet.gui

cli:
	python -m basenet.cli.main --nodes 24 --p 0.15

clean:
	rm -rf .pytest_cache .ruff_cache build dist *.egg-info
