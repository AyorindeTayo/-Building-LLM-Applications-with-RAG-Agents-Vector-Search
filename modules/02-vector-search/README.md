# Vector Search

[Course page](https://datatalks.club/courses/llm-zoomcamp/02-vector-search)

Embeddings, and how vector search compares with keyword search.

## Code in this repository

- `src/ragapp/search.py`: `VectorSearcher` with ONNX embeddings (fastembed)
- `pgvector_demo.py`: the same search inside PostgreSQL

## To do

- [ ] Embed two sentences yourself and compute their cosine similarity with numpy
- [ ] Run `evals/retrieval.py` and find questions where keyword search fails
- [ ] Run `pgvector_demo.py`
- [ ] Try sentence-transformers (in the `learn` group) and compare it with ONNX

## My notes
