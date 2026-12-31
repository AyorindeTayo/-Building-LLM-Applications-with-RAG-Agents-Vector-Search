# Hybrid search and reranking

Keyword search is good at exact terms, and vector search is good at meaning. Hybrid search runs both and merges
the results.

## The problem with scores

We can't simply add the scores, because the two searches use different scales. **Reciprocal rank fusion (RRF)**
ignores scores and only looks at positions:

```text
score = sum of 1 / (60 + position)
```

Suppose document B is second in both lists, and document A is first in only one:

- B: 1/62 + 1/62 = **0.032**
- A: 1/61 = **0.016**

B wins, because both searches agree on it. The number 60 is a common choice. It keeps the first place from
counting far too much.

The code is `reciprocal_rank_fusion` in [`search.py`](../../src/ragapp/search.py):

```python
from ragapp.search import reciprocal_rank_fusion

a, b, c = {"id": "A"}, {"id": "B"}, {"id": "C"}
print(reciprocal_rank_fusion([[a, b], [c, b]], limit=3))
```

RRF is also a simple form of **reranking**, which means putting results you already have in a better order.

## Does it help?

| Mode | Hit Rate | MRR |
|---|---|---|
| vector | 1.000 | 0.917 |
| hybrid | 1.000 | 0.798 |

Not here. MRR even drops, and one question shows why:

```python
from ragapp.data import fetch_documents
from ragapp.search import build_searcher, fastembed_embedder

documents = fetch_documents("data/sample_docs.json")
embed = fastembed_embedder("sentence-transformers/all-MiniLM-L6-v2")
question = "Can I store vectors in Postgres?"
for mode in ["keyword", "vector", "hybrid"]:
    found = build_searcher(mode, documents, embed).search(question, limit=3)
    print(f"{mode:8}", [doc["id"] for doc in found])
```

The right document is `vec-3`. Vector search has it first, but keyword search finds only `vec-1`. Because
`vec-1` is in both lists, RRF moves it to the top. A weak search can pull down a strong one.

Your data may be different, above all if people search for codes, names or product numbers. Measure it.

## Try it

- Change `reciprocal_rank_fusion` so that vector results count twice as much. Does MRR recover?
- Read about cross-encoders, models that score a question and a document together. They usually rank better than
  RRF, but are slower.

---

[← Introduction](01-intro.md) · [Module overview](README.md) · [Query rewriting →](03-query-rewriting.md)
