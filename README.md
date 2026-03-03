# dlt-pokemon-pipeline

Minimal starter pipeline using `dlt` with `duckdb` destination.

## Setup

```bash
uv sync
```

## Run

```bash
uv run python pokemon_pipeline.py
```

This loads 30 Pokémon rows from PokéAPI into a DuckDB destination via dlt.
