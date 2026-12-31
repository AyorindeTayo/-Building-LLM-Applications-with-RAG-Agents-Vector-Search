# pgvector

Our index lives in memory and is rebuilt every time the API starts. For 14 documents that takes a moment. For
a million it doesn't work, so vectors are usually kept in a database.

[pgvector](https://github.com/pgvector/pgvector) adds vectors to PostgreSQL. If you already use PostgreSQL, you
don't need a separate vector database.

## Run the demo

Start the database and set `DATABASE_URL`, as described in the
[main README](../../README.md#store-conversations-while-running-locally). Then run:

```bash
uv run --group learn python modules/02-vector-search/pgvector_demo.py "store vectors in postgres"
```

It prints the three closest questions with their similarity.

## How it works

The full code is in [`pgvector_demo.py`](pgvector_demo.py). In SQL, it comes down to this:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE pgvector_demo (question TEXT, embedding vector(384));

SELECT question, 1 - (embedding <=> :query) AS similarity
FROM pgvector_demo
ORDER BY embedding <=> :query
LIMIT 3;
```

- `vector(384)` is a column for vectors of 384 numbers, the size our model produces.
- `<=>` is the cosine distance. Smaller means closer, so `1 - distance` is the similarity.

## Indexes

Without an index, PostgreSQL compares the query with every row. That is exact, and fast enough for small
tables. For large ones, add an HNSW index:

```sql
CREATE INDEX ON pgvector_demo USING hnsw (embedding vector_cosine_ops);
```

It is much faster on large tables but approximate, so it can miss a good match now and then.

## Try it

- Add a `section` column to the demo and only search in one section with `WHERE`. Combining filters with vector
  search is a strong reason to use a database.

---

[← Vector search](03-vector-search.md) · [Module overview](README.md) · [Next steps →](05-next-steps.md)
