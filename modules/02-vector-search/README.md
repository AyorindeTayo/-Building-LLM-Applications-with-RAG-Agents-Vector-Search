# Module 2: Vector Search

[Course page](https://datatalks.club/courses/llm-zoomcamp/02-vector-search)

Embeddings, and how vector search compares with keyword search.

## Lessons

1. [Introduction](01-intro.md): why matching words isn't enough
2. [Embeddings](02-embeddings.md): turning meaning into numbers
3. [Vector search](03-vector-search.md): searching the knowledge base by meaning
4. [pgvector](04-pgvector.md): vector search inside PostgreSQL
5. [Next steps](05-next-steps.md): what to remember and where to go

## Code in this repository

- `src/ragapp/search.py`: `VectorSearcher` with ONNX embeddings (fastembed)
- `pgvector_demo.py`: the same search inside PostgreSQL

## To do

- [ ] Embed two sentences yourself and compute their cosine similarity with numpy
- [ ] Run `evals/retrieval.py` and find questions where keyword search fails
- [ ] Run `pgvector_demo.py`
- [ ] Try sentence-transformers (in the `learn` group) and compare it with ONNX

## My notes
