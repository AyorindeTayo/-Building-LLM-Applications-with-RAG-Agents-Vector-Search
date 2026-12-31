# Module 6: Best Practices

[Course page](https://datatalks.club/courses/llm-zoomcamp/06-best-practices)

Hybrid search, reranking, query rewriting and LangChain.

## Lessons

1. [Introduction](01-intro.md): ways to improve search
2. [Hybrid search and reranking](02-hybrid-search.md): combining two result lists
3. [Query rewriting](03-query-rewriting.md): improving the question first
4. [LangChain](04-langchain.md): the same pipeline with a framework
5. [Next steps](05-next-steps.md): what to remember and where to go

## Code in this repository

- `src/ragapp/search.py`: `HybridSearch` and reciprocal rank fusion
- `src/ragapp/rag.py`: query rewriting
- `langchain_rag.py`: the same flow in LangChain

## To do

- [ ] Does hybrid beat vector search on your data? Measure it
- [ ] Give the two rankings different weights in the fusion
- [ ] Run `langchain_rag.py`

## My notes
