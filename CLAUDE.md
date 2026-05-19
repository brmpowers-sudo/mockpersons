# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

`mockpersons` is a PyPI-published Python package that generates realistic mock person data (names, emails, IPs) from a bundled dataset of ~1 000 records. No external dependencies.

## Project structure

```
src/mockpersons/
  __init__.py       — public API exports + __version__
  _generator.py     — Person dataclass, data loading, generate_person/generate_people
  data/MOCK_DATA.csv — bundled source dataset
tests/
examples/basic_usage.py
pyproject.toml      — hatchling build, PyPI metadata
```

## Commands

**Install in editable mode (required before running tests or examples):**
```bash
pip install -e .
```

**Run tests:**
```bash
pytest
# single test:
pytest tests/test_generator.py::test_seed_reproducible
```

**Run example:**
```bash
python examples/basic_usage.py
```

**Build distribution packages:**
```bash
pip install hatch
hatch build        # produces dist/*.whl and dist/*.tar.gz
```

**Publish to PyPI:**
```bash
pip install twine
twine upload dist/*
# First time: twine upload --repository testpypi dist/*  (test on test.pypi.org)
```

## Public API

Four exports from `mockpersons`:
- `Person` — dataclass (id, first_name, last_name, email, gender, ip_address) with `.full_name` property and `.to_dict()`
- `generate_person(seed=None)` — returns one random `Person`
- `generate_people(n, seed=None)` — returns list of n random `Person` objects (with replacement)
- `dataset_size()` — returns count of records in bundled CSV

## Key conventions

- Data is loaded lazily on first call and cached in a module-level `_DATA` variable.
- Seeded calls use `random.Random(seed)` (not the global random state) so they don't affect callers' random state.
- `_generator.py` is private (underscore prefix); consumers import from the package root.
- Before bumping `__version__` in `__init__.py`, also update it in `pyproject.toml` — they must stay in sync.
