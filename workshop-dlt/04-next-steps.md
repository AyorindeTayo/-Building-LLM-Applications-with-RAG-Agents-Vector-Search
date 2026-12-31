# Next steps

## What we covered

- A pipeline fetches, cleans and stores data.
- `replace` suits small, complete sources. `merge` with an incremental field suits growing ones.
- Stable ids keep loads repeatable.
- Analysis belongs on a copy, not on the live database.

## Ideas

- Load documents from a REST API instead of a file. dlt has a
  [REST API source](https://dlthub.com/docs/dlt-ecosystem/verified-sources/rest_api/) for this.
- Load the `feedback` table too, and find out which mode gets the most thumbs up.
- Run `traces.py` from a Kestra flow every night.

Your data is now loaded and searchable. In [module 4](../04-evaluation/README.md) we measure how good the
answers are.

---

[← Loading conversations](03-load-traces.md) · [Module overview](README.md) · [Module 4: Evaluation →](../04-evaluation/README.md)
