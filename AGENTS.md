# Agent notes

- Requires Python 3.13+ and `uv`; use `uv run` so the locked dev tools are available.
- CLI entrypoint is `sloperator.py`; the pipeline is lexer → parser → evaluator, wired in `sloperator/runner.py`. Keep language behavior consistent with `docs/spec.md`.
- Focused checks: `uv run pytest tests/test_parser.py` (or any individual test file); full checks from the repo root: `uv run ruff format --check`, `uv run ruff check`, `uv run ty check`, `uv run pytest`.
- `--check` validates lexing/parsing only; it deliberately does not execute programs or perform runtime name checks.
- Tests include subprocess CLI coverage and parametrize every `examples/*.slop` file; add new examples with output and successful execution in mind.
- Playground server is started with `uv run playground/server.py` and serves at `http://localhost:8080`.
