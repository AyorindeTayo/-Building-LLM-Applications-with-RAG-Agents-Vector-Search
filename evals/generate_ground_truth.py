"""Ask the LLM for realistic questions about each document (module 4). Costs money.

uv run python evals/generate_ground_truth.py --documents 3 --output data/generated.json
"""

import argparse
import json
from pathlib import Path

from pydantic import BaseModel

from ragapp.config import get_settings
from ragapp.data import fetch_documents
from ragapp.llm import LLM

INSTRUCTIONS = """Write questions a real user might ask that this record answers.
Each question must be complete and must reuse as few words from the record as possible."""


class Questions(BaseModel):
    questions: list[str]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--documents", type=int, default=3)
    parser.add_argument("--per-document", type=int, default=3)
    parser.add_argument("--output", type=Path, default=Path("data/generated.json"))
    args = parser.parse_args()

    settings = get_settings()
    llm = LLM.from_settings(settings)
    rows = []
    for doc in fetch_documents(settings.data_source)[: args.documents]:
        prompt = f"Write {args.per_document} questions.\n\n{json.dumps(doc, ensure_ascii=False)}"
        generated = llm.parse(prompt, INSTRUCTIONS, Questions).questions
        rows += [{"question": question, "document": doc["id"]} for question in generated]
    args.output.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {len(rows)} questions to {args.output}. Usage: {llm.usage}")


if __name__ == "__main__":
    main()
