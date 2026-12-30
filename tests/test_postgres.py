"""CI runs these against a PostgreSQL service. Locally, set TEST_DATABASE_URL to run them."""

import os
import uuid

import psycopg
import pytest

from ragapp.config import Settings
from ragapp.data import load_documents
from ragapp.ingest import run_ingestion
from ragapp.llm import Usage
from ragapp.monitoring import Monitor, UnknownConversation

DATABASE_URL = os.getenv("TEST_DATABASE_URL")
pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(not DATABASE_URL, reason="TEST_DATABASE_URL is not set"),
]


def test_ingestion_is_repeatable():
    settings = Settings(
        _env_file=None, database_url=DATABASE_URL, data_source="data/sample_docs.json"
    )
    expected = run_ingestion(settings)
    run_ingestion(settings)
    # A source that doesn't exist proves the documents came from the database.
    assert len(load_documents("missing.json", DATABASE_URL)) == expected


def test_conversation_and_feedback_are_stored():
    monitor = Monitor(DATABASE_URL)
    conversation_id = monitor.log_conversation("q", "a", "rag", "m", Usage(1, 2, 0.1), 0.5)
    monitor.log_feedback(uuid.UUID(conversation_id), 1)
    with psycopg.connect(DATABASE_URL) as conn:
        row = conn.execute(
            "SELECT c.question, f.score FROM conversations c JOIN feedback f"
            " ON f.conversation_id = c.id WHERE c.id = %s",
            (conversation_id,),
        ).fetchone()
    assert row == ("q", 1)
    with pytest.raises(UnknownConversation):
        monitor.log_feedback(uuid.uuid4(), 1)
