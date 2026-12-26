# Sloperator

A tree-walking interpreter for SlopLang, written in Python.

## Commands

```bash
uv run sloperator.py examples/fib.slop
uv run sloperator.py --check path/to/program.slop
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
uv run playground/server.py
```

The playground is available at <http://localhost:8080> after starting its server.

## Language Reference

See the [SlopLang specification](docs/spec.md) for syntax, semantics, examples, and typing help.

## Project Layout

| Path                    | Purpose                                      |
| ----------------------- | -------------------------------------------- |
| `sloperator.py`         | Command-line entrypoint                     |
| `sloperator/lexer/`     | Source text to tokens                       |
| `sloperator/parser/`    | Tokens to abstract syntax tree               |
| `sloperator/evaluator/` | Runtime values and interpreter              |
| `sloperator/runner.py`  | Connects the language processing stages     |
| `examples/`             | Example SlopLang programs                    |
| `tests/`                | Pytest suite                                |
| `playground/`           | Web playground                               |
