# Introduction

Before anything can be searched, the data has to be fetched, cleaned and stored. That is a data pipeline. We
use [dlt](https://dlthub.com/) ("data load tool"), a Python library that does the repetitive parts.

## What dlt does for you

Writing rows to a database looks simple. Then a field is missing, a new one appears, or the connection breaks
halfway. dlt:

- creates the tables and picks column types from your data
- adds columns when new fields appear
- remembers what it already loaded
- writes to many databases with the same code

## Three words to know

| Word | Meaning |
|---|---|
| Resource | A stream of rows, such as our documents |
| Destination | Where they go, such as PostgreSQL or DuckDB |
| Pipeline | Connects the two and keeps track of its state |

## Two pipelines in this project

| Pipeline | From | To | How |
|---|---|---|---|
| [`ingest.py`](../../src/ragapp/ingest.py) | JSON file or URL | PostgreSQL or DuckDB | Replaces everything |
| [`traces.py`](../../pipelines/traces.py) | Conversations in PostgreSQL | DuckDB | Adds only new rows |

They show the two most common ways to load data.

---

[Module overview](README.md) · [Loading the documents →](02-load-documents.md)
