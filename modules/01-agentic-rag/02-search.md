# Search

The "R" in RAG is retrieval. If search returns the wrong documents, even the best model can't answer well.

## Search the knowledge base

```python
from ragapp.data import fetch_documents
from ragapp.search import KeywordSearch

documents = fetch_documents("data/sample_docs.json")
searcher = KeywordSearch(documents)

for doc in searcher.search("Who decides what to search for in agentic RAG?", limit=3):
    print(doc["id"], doc["question"])
```

The first result is `agent-1`, *What makes a RAG system agentic?*, which is the right one.

`KeywordSearch` uses [minsearch](https://github.com/alexeygrigorev/minsearch), a small search library that
runs in memory. It scores a document by the words it shares with the query. Rare words count more than
common ones.

## Boosting

A match in the question field usually tells us more than a match in the answer. So each field gets a weight:

```python
self.boost = {"question": question_boost, "answer": 1.0, "section": 0.5}
```

By default `question_boost` is `2.0`, so a match in the question counts twice as much as one in the answer.

## Where keywords fail

```python
print(searcher.search("The chatbot invents facts, what can I do?"))
```

This prints an empty list. The knowledge base does have an answer, *Why does the assistant make things up?*,
but the two texts share no useful words. Keyword search compares words, not meaning. We solve that in
[module 2](../02-vector-search/README.md).

## Try it

- Search for `pgvector`, then for `vectors in Postgres`. Which one finds `vec-3`?
- Create `KeywordSearch(documents, question_boost=0.5)` and see if any order changes.

---

[← Introduction](01-intro.md) · [Module overview](README.md) · [The RAG pipeline →](03-rag-pipeline.md)
