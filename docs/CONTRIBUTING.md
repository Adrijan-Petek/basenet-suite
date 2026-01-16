# Contributing

## Development setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e ".[dev]"
```

## Run tests
```bash
pytest -q
```

## Lint
```bash
ruff check .
ruff format .
```

## Pull Requests
- Keep changes focused and small
- Add or update tests when behavior changes
- Update documentation if user-facing behavior changes
