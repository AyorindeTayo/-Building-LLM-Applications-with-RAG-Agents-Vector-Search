# Workshop: Data Ingestion with dlt

dlt pipelines that load documents and copy LLM traces for analysis.

## Code in this repository

- `src/ragapp/ingest.py`: documents to PostgreSQL (or DuckDB)
- `pipelines/traces.py`: conversations to DuckDB, incrementally

## To do

- [ ] Run `uv run python -m ragapp.ingest`
- [ ] Ask a few questions in the UI, then run `uv run python pipelines/traces.py`
- [ ] Run it again and check that only new rows are loaded

## My notes
