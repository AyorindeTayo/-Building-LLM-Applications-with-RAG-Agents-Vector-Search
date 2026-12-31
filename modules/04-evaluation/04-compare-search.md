# Comparing search modes

## Run it

```bash
uv run python evals/retrieval.py
```

| Mode | Hit Rate | MRR |
|---|---|---|
| keyword | 0.571 | 0.488 |
| vector | 1.000 | 0.917 |
| hybrid | 1.000 | 0.798 |

Vector search wins here, so it is the default. Hybrid search is a mix of both, explained in
[module 6](../06-best-practices/README.md).

## Be careful with small tests

With 14 questions, a single one changes the Hit Rate by 7 points. And these questions were written with
different words from the documents, which makes keyword search look bad. These numbers show that the tools work.
They don't show that vector search is always best.

## Look at the failures

The average tells you *that* something is wrong. The single cases tell you *what*:

```python
import json

from ragapp.data import fetch_documents
from ragapp.search import KeywordSearch

searcher = KeywordSearch(fetch_documents("data/sample_docs.json"))
with open("data/ground_truth.json", encoding="utf-8") as file:
    ground_truth = json.load(file)

for item in ground_truth:
    found = [doc["id"] for doc in searcher.search(item["question"], limit=3)]
    if item["document"] not in found:
        print(item["document"], found, item["question"])
```

## Tune one thing at a time

```python
from ragapp.evaluation import evaluate_search

for boost in [0.5, 1, 2, 5]:
    keyword = KeywordSearch(fetch_documents("data/sample_docs.json"), question_boost=boost)
    print(boost, evaluate_search(ground_truth, keyword, limit=3))
```

The Hit Rate stays at 0.571 for every boost. A weight can change the order of matches, but it can't find a
document that shares no words with the question. Knowing that a setting *doesn't* help is a result too.

## Keep a record with MLflow

```bash
uv run --group eval python evals/retrieval.py --mlflow
uv run --group eval mlflow ui --backend-store-uri sqlite:///mlflow.db
```

MLflow saves the settings and scores of each run, so you can compare them later.

## Try it

- Run with `--limit 1` and `--limit 5`. How do the scores change?

---

[← Search metrics](03-search-metrics.md) · [Module overview](README.md) · [LLM as a judge →](05-llm-judge.md)
