"""Compare plain RAG, RAG with rewriting and the agent using an LLM judge.

This calls the LLM and costs money. Start small:
uv run python evals/answers.py --questions 3
"""

import argparse
import json
from collections import Counter
from pathlib import Path

from ragapp.agent import run_agent
from ragapp.config import get_settings
from ragapp.data import fetch_documents
from ragapp.evaluation import judge
from ragapp.llm import LLM
from ragapp.rag import answer_question
from ragapp.search import build_searcher, fastembed_embedder


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--questions", type=int, default=5)
    args = parser.parse_args()

    settings = get_settings()
    documents = {doc["id"]: doc for doc in fetch_documents(settings.data_source)}
    embed = fastembed_embedder(settings.embedding_model)
    searcher = build_searcher(settings.search_mode, list(documents.values()), embed)
    ground_truth = json.loads(Path("data/ground_truth.json").read_text(encoding="utf-8"))
    llm = LLM.from_settings(settings)

    approaches = {
        "rag": lambda q: answer_question(q, searcher, llm),
        "rag_rewrite": lambda q: answer_question(q, searcher, llm, rewrite=True),
        "agent": lambda q: run_agent(q, searcher, llm),
    }
    for name, approach in approaches.items():
        verdicts = Counter(
            judge(
                item["question"],
                approach(item["question"]).text,
                llm,
                reference=documents[item["document"]]["answer"],
            ).relevance
            for item in ground_truth[: args.questions]
        )
        print(name, dict(verdicts))
    print("usage", llm.usage)


if __name__ == "__main__":
    main()
