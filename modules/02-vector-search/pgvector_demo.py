"""Vector search inside PostgreSQL. Needs DATABASE_URL and the `learn` dependency group.

uv run --group learn python modules/02-vector-search/pgvector_demo.py "store vectors in postgres"
"""

import sys

import psycopg
from pgvector.psycopg import register_vector

from ragapp.config import get_settings
from ragapp.data import fetch_documents
from ragapp.search import fastembed_embedder


def main(query: str) -> None:
    settings = get_settings()
    if not settings.database_url:
        raise SystemExit("Set DATABASE_URL first (see .env.example)")
    documents = fetch_documents(settings.data_source)
    embed = fastembed_embedder(settings.embedding_model)
    vectors = embed([f"{d['question']} {d['answer']}" for d in documents])

    with psycopg.connect(settings.database_url) as conn:
        conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
        register_vector(conn)
        conn.execute("DROP TABLE IF EXISTS pgvector_demo")
        conn.execute(
            f"CREATE TABLE pgvector_demo (question TEXT, embedding vector({vectors.shape[1]}))"
        )
        with conn.cursor() as cursor:
            cursor.executemany(
                "INSERT INTO pgvector_demo VALUES (%s, %s)",
                [(d["question"], v) for d, v in zip(documents, vectors, strict=True)],
            )
        # <=> is cosine distance, so 1 - distance is the similarity.
        rows = conn.execute(
            "SELECT question, 1 - (embedding <=> %(q)s) FROM pgvector_demo"
            " ORDER BY embedding <=> %(q)s LIMIT 3",
            {"q": embed([query])[0]},
        ).fetchall()
    for question, similarity in rows:
        print(f"{similarity:.3f}  {question}")


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or "How do I store vectors in Postgres?")
