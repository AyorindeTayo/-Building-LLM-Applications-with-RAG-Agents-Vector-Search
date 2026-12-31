# Vector search

## The index

`VectorSearcher` in [`search.py`](../../src/ragapp/search.py) embeds the question and answer of each document
together:

```python
self.index.fit(embed([f"{d['question']} {d['answer']}" for d in documents]), documents)
```

A search embeds the query and returns the closest documents:

```python
return self.index.search(self.embed([query])[0], num_results=limit)
```

## Compare it with keyword search

```python
from ragapp.data import fetch_documents
from ragapp.search import build_searcher, fastembed_embedder

documents = fetch_documents("data/sample_docs.json")
embed = fastembed_embedder("sentence-transformers/all-MiniLM-L6-v2")

for question in [
    "The chatbot invents facts, what can I do?",
    "What chunk size should I use for big texts?",
    "Can I store vectors in Postgres?",
]:
    print(question)
    for mode in ["keyword", "vector"]:
        found = build_searcher(mode, documents, embed).search(question, limit=3)
        print(f"  {mode:8}", [doc["id"] for doc in found])
```

| Question | Right one | Keyword | Vector |
|---|---|---|---|
| The chatbot invents facts... | `rag-2` | nothing | third |
| What chunk size... | `rag-3` | not found | first |
| Can I store vectors in Postgres? | `vec-3` | not found | first |

In the last question, keyword search treats "vectors" and "vector", or "Postgres" and "PostgreSQL", as
different words.

## Vector search isn't always better

Keyword search is often stronger for exact terms, such as error codes, product numbers and names. Vector search
also always returns something, even for a question your documents don't cover. That is why the prompt tells the
model to say when it doesn't know.

## Use it in the app

`vector` is already the default. To change it, set `SEARCH_MODE` in `.env` and restart the API.

## Try it

- Search for "How do I bake bread?" in both modes. What comes back?
- Find a question where keyword search beats vector search.

---

[← Embeddings](02-embeddings.md) · [Module overview](README.md) · [pgvector →](04-pgvector.md)
