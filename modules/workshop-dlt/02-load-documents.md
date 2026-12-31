# Loading the documents

## Run it

```bash
uv run python -m ragapp.ingest
```

With the sample data it prints `Loaded 14 documents`. It writes to PostgreSQL if `DATABASE_URL` is set, and
otherwise to the file `local.duckdb`. The app itself only reads from PostgreSQL. The DuckDB file is for
practice.

## Clean first

Every document goes through `normalise` in [`data.py`](../../src/ragapp/data.py). It trims the texts and
creates an `id` if there is none:

```python
doc_id = raw.get("id") or hashlib.sha256(f"{question}|{answer}".encode()).hexdigest()[:12]
```

The id is calculated from the text, so the same entry gets the same id every time. A random id would change on
every load and break your evaluation data.

## Then load

```python
resource = dlt.resource(
    documents, name="documents", primary_key="id", write_disposition="replace"
)
pipeline.run(resource).raise_on_failed_jobs()
```

- `replace` empties the table first. Entries that were deleted at the source disappear here too.
- `raise_on_failed_jobs` turns a failed load into an error, so Kestra can see it and try again.

## Look at the result

If you loaded into DuckDB:

```python
import duckdb

with duckdb.connect("local.duckdb", read_only=True) as db:
    print(db.sql("SELECT section, count(*) AS entries FROM knowledge.documents GROUP BY section"))
```

## Try it

- Add an entry with an extra field to a copy of the sample data. Then change `normalise` to keep it and look at
  the table.

---

[← Introduction](01-intro.md) · [Module overview](README.md) · [Loading conversations →](03-load-traces.md)
