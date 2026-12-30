"""Retrieval metrics and an LLM judge."""

from typing import Literal

from pydantic import BaseModel

from ragapp.llm import LLM
from ragapp.search import Searcher


def hit_rate(relevance: list[list[bool]]) -> float:
    """Share of questions whose expected document was found at all."""
    return sum(any(row) for row in relevance) / len(relevance)


def mrr(relevance: list[list[bool]]) -> float:
    """Mean reciprocal rank: 1.0 when the expected document is always first."""
    return sum(1 / (row.index(True) + 1) for row in relevance if True in row) / len(relevance)


def evaluate_search(ground_truth: list[dict], searcher: Searcher, limit: int = 5) -> dict:
    if not ground_truth:
        raise ValueError("The ground truth is empty")
    relevance = [
        [doc["id"] == item["document"] for doc in searcher.search(item["question"], limit=limit)]
        for item in ground_truth
    ]
    return {"hit_rate": hit_rate(relevance), "mrr": mrr(relevance)}


class Verdict(BaseModel):
    explanation: str
    relevance: Literal["RELEVANT", "PARTLY_RELEVANT", "NON_RELEVANT"]


JUDGE_INSTRUCTIONS = """You grade a RAG system. Compare the ANSWER with the QUESTION and, when
given, the REFERENCE answer. Explain briefly, then choose RELEVANT, PARTLY_RELEVANT or
NON_RELEVANT."""


def judge(question: str, answer: str, llm: LLM, reference: str = "") -> Verdict:
    prompt = f"QUESTION: {question}\n\nANSWER: {answer}\n\nREFERENCE: {reference or '(none)'}"
    return llm.parse(prompt, JUDGE_INSTRUCTIONS, Verdict)
