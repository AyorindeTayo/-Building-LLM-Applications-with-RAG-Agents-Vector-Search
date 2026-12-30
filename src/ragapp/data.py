"""Load documents. Every document is a dict with id, section, question and answer.

For the capstone, change `normalise` so your own dataset maps to those four fields.
"""

import hashlib
import json
from pathlib import Path

import httpx
import psycopg

FIELDS = ("id", "section", "question", "answer")


def normalise(raw: dict) -> dict:
    question = raw["question"].strip()
    answer = raw["answer"].strip()
    doc_id = raw.get("id") or hashlib.sha256(f"{question}|{answer}".encode()).hexdigest()[:12]
    return {
        "id": str(doc_id),
        "section": raw.get("section", ""),
        "question": question,
        "answer": answer,
    }


def fetch_documents(source: str) -> list[dict]:
    if source.startswith(("http://", "https://")):
        response = httpx.get(source, timeout=30, follow_redirects=True)
        response.raise_for_status()
        raw = response.json()
    else:
        raw = json.loads(Path(source).read_text(encoding="utf-8"))
    return [normalise(doc) for doc in raw]


def load_from_database(database_url: str) -> list[dict]:
    """Read what the dlt pipeline loaded. Returns [] if ingestion has not run yet."""
    with psycopg.connect(database_url) as conn:
        try:
            rows = conn.execute(
                "SELECT id, section, question, answer FROM knowledge.documents ORDER BY id"
            ).fetchall()
        except psycopg.errors.UndefinedTable:
            return []
    return [dict(zip(FIELDS, row, strict=True)) for row in rows]


def load_documents(source: str, database_url: str | None = None) -> list[dict]:
    if database_url:
        documents = load_from_database(database_url)
        if documents:
            return documents
    return fetch_documents(source)
