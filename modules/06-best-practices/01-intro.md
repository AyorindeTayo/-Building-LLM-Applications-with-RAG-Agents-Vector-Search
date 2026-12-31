# Introduction

The app works, and we can measure it. This module covers techniques that can make search better:

| Technique | Idea | Extra cost |
|---|---|---|
| Hybrid search | Combine keywords and meaning | Almost none |
| Reranking | Put the results in a better order | Almost none with our method |
| Query rewriting | Improve the question before searching | One LLM call |

*Can* is the important word. None of them helps in every project. Each one adds complexity, so test it with the
tools from [module 4](../04-evaluation/README.md) and keep it only if the numbers improve.

The last lesson rebuilds our pipeline with LangChain, so you can compare a framework with plain Python.

---

[Module overview](README.md) · [Hybrid search and reranking →](02-hybrid-search.md)
