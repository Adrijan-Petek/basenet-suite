# BaseNet Suite (CLI + GUI)

BaseNet Suite is a GitHub-ready, multi-module starter repository for generating and exporting
random networks (graphs). It demonstrates a professional Python workflow while keeping the runtime
dependency footprint minimal.

## Capabilities
- Random network generators:
  - **Erdos–Renyi** (`erdos_renyi`)
  - **Barabási–Albert** (`barabasi_albert`)
  - **Watts–Strogatz** (`watts_strogatz`)
- Outputs:
  - **JSON** export for data pipelines
  - **DOT** export for GraphViz
- Interfaces:
  - **CLI** for automation
  - **Tkinter GUI** for interactive generation and preview
- Engineering workflow:
  - **ruff** lint + formatting
  - **pytest** unit tests
  - **GitHub Actions CI**
  - docs, examples, scripts, Docker

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e ".[dev]"
```

### Run the GUI
```bash
basenet-gui
```

### Run the CLI
```bash
basenet --model erdos_renyi --nodes 30 --p 0.12 --seed 7 --out network.json
basenet --model watts_strogatz --nodes 40 --k 6 --beta 0.25 --format dot --out network.dot
```

## Repository Tour
- `basenet/` — library code (models, generators, layouts, IO)
- `basenet/cli/` — CLI entrypoint
- `basenet/gui/` — GUI app
- `docs/` — architecture + contributing guides
- `examples/` — minimal runnable examples
- `scripts/` — helper scripts
- `.github/` — CI + dependabot

## Workflow

### Lint
```bash
ruff check .
ruff format .
```

### Test
```bash
pytest -q
```

### Docker
```bash
docker build -t basenet-suite .
docker run --rm basenet-suite
```

## Notes on the GUI
The GUI focuses on a responsive preview rather than high-fidelity graph drawing. For dense graphs,
export JSON/DOT and visualize using specialized tools.

## License
MIT
