"""Keyword, vector and hybrid search over the same documents."""

from collections.abc import Callable, Sequence
from functools import lru_cache
from typing import Protocol

import numpy as np
from minsearch import Index, VectorSearch

Embedder = Callable[[Sequence[str]], np.ndarray]
MODES = ("keyword", "vector", "hybrid")


class Searcher(Protocol):
    def search(self, query: str, limit: int = 5) -> list[dict]: ...


@lru_cache
def _embedding_model(model_name: str):
    # ONNX runtime instead of PyTorch keeps the Docker image small (module 2, lesson 9).
    from fastembed import TextEmbedding

    return TextEmbedding(model_name)


def fastembed_embedder(model_name: str) -> Embedder:
    def embed(texts: Sequence[str]) -> np.ndarray:
        return np.array(list(_embedding_model(model_name).embed(list(texts))))

    return embed


class KeywordSearch:
    def __init__(self, documents: list[dict], question_boost: float = 2.0):
        self.boost = {"question": question_boost, "answer": 1.0, "section": 0.5}
        self.index = Index(
            text_fields=list(self.boost),
            keyword_fields=["id"],
            vectorizer_params={"stop_words": "english"},
        )
        self.index.fit(documents)

    def search(self, query: str, limit: int = 5) -> list[dict]:
        return self.index.search(query, boost_dict=self.boost, num_results=limit)


class VectorSearcher:
    def __init__(self, documents: list[dict], embed: Embedder):
        self.embed = embed
        self.index = VectorSearch(keyword_fields=["id"])
        self.index.fit(embed([f"{d['question']} {d['answer']}" for d in documents]), documents)

    def search(self, query: str, limit: int = 5) -> list[dict]:
        return self.index.search(self.embed([query])[0], num_results=limit)


def reciprocal_rank_fusion(rankings: list[list[dict]], limit: int, k: int = 60) -> list[dict]:
    """Re-rank several result lists into one: score = sum of 1 / (k + rank)."""
    scores: dict[str, float] = {}
    documents: dict[str, dict] = {}
    for ranking in rankings:
        for rank, doc in enumerate(ranking, start=1):
            scores[doc["id"]] = scores.get(doc["id"], 0.0) + 1 / (k + rank)
            documents[doc["id"]] = doc
    best = sorted(scores, key=scores.__getitem__, reverse=True)
    return [documents[doc_id] for doc_id in best[:limit]]


class HybridSearch:
    def __init__(self, searchers: list[Searcher]):
        self.searchers = searchers

    def search(self, query: str, limit: int = 5) -> list[dict]:
        rankings = [s.search(query, limit=limit * 2) for s in self.searchers]
        return reciprocal_rank_fusion(rankings, limit)


def build_searcher(mode: str, documents: list[dict], embed: Embedder) -> Searcher:
    if mode == "keyword":
        return KeywordSearch(documents)
    if mode == "vector":
        return VectorSearcher(documents, embed)
    if mode == "hybrid":
        return HybridSearch([KeywordSearch(documents), VectorSearcher(documents, embed)])
    raise ValueError(f"Unknown search mode {mode!r}, expected one of {MODES}")
