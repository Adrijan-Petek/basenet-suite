# Architecture

BaseNet Suite is organized as a small but production-style Python project.

- `basenet/core`: foundational models and validation
- `basenet/algorithms`: graph generators (ER/BA/WS)
- `basenet/layouts`: simple layouts for preview (circular/random)
- `basenet/io`: export formats (JSON/DOT)
- `basenet/cli`: command-line interface
- `basenet/gui`: Tkinter GUI

The intent is to keep the dependency footprint minimal while demonstrating a clean workflow:
linting, tests, CI, examples, and docs.
