# Loading conversations

Every conversation is stored in PostgreSQL ([module 5](../05-monitoring/README.md)). For heavy analysis it is
better to work on a copy, so the app isn't slowed down. [`traces.py`](../../pipelines/traces.py) copies the
conversations to DuckDB, a database in a single file that is made for analysis.

## Only new rows

Conversations are added all the time, so copying everything on each run would be wasteful. dlt remembers the
newest `created_at` it has seen:

```python
created_at=dlt.sources.incremental("created_at"),  # noqa: B008
```

The next run only asks for rows from that moment on. Rows with exactly the same time are read again, so none
are lost.

## No duplicates

```python
@dlt.resource(name="conversations", primary_key="id", write_disposition="merge")
```

`merge` compares the primary key. A row that already exists is updated, not added a second time.

| | `replace` | `append` | `merge` |
|---|---|---|---|
| Does | Empties the table, loads all | Adds rows | Updates or adds by key |
| Good for | Small data, full copies | Events that never change | Growing or changing data |

## Run it

Set `DATABASE_URL`, ask a few questions in the UI (**paid**) and run:

```bash
uv run python pipelines/traces.py
```

It prints calls, average time, tokens and cost for each mode.

## Try it

- Run it twice. The number of calls should stay the same.
- Ask one more question and run it again.

---

[← Loading the documents](02-load-documents.md) · [Module overview](README.md) · [Next steps →](04-next-steps.md)
