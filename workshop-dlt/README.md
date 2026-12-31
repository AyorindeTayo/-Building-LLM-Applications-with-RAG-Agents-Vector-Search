# Workshop: Data Ingestion with dlt

dlt pipelines that load documents and copy LLM traces for analysis.

## Lessons

1. [Introduction](01-intro.md): what a data pipeline does
2. [Loading the documents](02-load-documents.md): replacing a whole table
3. [Loading conversations](03-load-traces.md): copying only what is new
4. [Next steps](04-next-steps.md): what to remember and where to go

## Code in this repository

- `src/ragapp/ingest.py`: documents to PostgreSQL (or DuckDB)
- `pipelines/traces.py`: conversations to DuckDB, incrementally

## To do

- [ ] Run `uv run python -m ragapp.ingest`
- [ ] Ask a few questions in the UI, then run `uv run python pipelines/traces.py`
- [ ] Run it again and check that only new rows are loaded

## My notes
