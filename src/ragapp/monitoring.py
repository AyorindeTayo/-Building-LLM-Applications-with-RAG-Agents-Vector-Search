"""Store conversations and feedback in PostgreSQL. Grafana reads the same tables."""

import uuid

import psycopg

from ragapp.llm import Usage

SCHEMA = """
CREATE TABLE IF NOT EXISTS conversations (
    id UUID PRIMARY KEY,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    question TEXT NOT NULL,
    answer TEXT NOT NULL,
    mode TEXT NOT NULL,
    model TEXT NOT NULL,
    input_tokens INTEGER NOT NULL,
    output_tokens INTEGER NOT NULL,
    cost_usd DOUBLE PRECISION NOT NULL,
    response_seconds DOUBLE PRECISION NOT NULL
);
CREATE TABLE IF NOT EXISTS feedback (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    conversation_id UUID NOT NULL REFERENCES conversations (id),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    score SMALLINT NOT NULL CHECK (score IN (-1, 1))
);
"""


class UnknownConversation(Exception):
    pass


class Monitor:
    """Does nothing when database_url is empty, so the app also runs without PostgreSQL."""

    def __init__(self, database_url: str | None):
        self.database_url = database_url
        if database_url:
            with psycopg.connect(database_url) as conn:
                conn.execute(SCHEMA)

    @property
    def enabled(self) -> bool:
        return bool(self.database_url)

    def log_conversation(
        self, question: str, answer: str, mode: str, model: str, usage: Usage, seconds: float
    ) -> str:
        conversation_id = uuid.uuid4()
        if self.enabled:
            with psycopg.connect(self.database_url) as conn:
                conn.execute(
                    """INSERT INTO conversations (id, question, answer, mode, model, input_tokens,
                       output_tokens, cost_usd, response_seconds)
                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                    (
                        conversation_id,
                        question,
                        answer,
                        mode,
                        model,
                        usage.input_tokens,
                        usage.output_tokens,
                        usage.cost_usd,
                        seconds,
                    ),
                )
        return str(conversation_id)

    def log_feedback(self, conversation_id: uuid.UUID, score: int) -> None:
        if not self.enabled:
            return
        try:
            with psycopg.connect(self.database_url) as conn:
                conn.execute(
                    "INSERT INTO feedback (conversation_id, score) VALUES (%s, %s)",
                    (conversation_id, score),
                )
        except psycopg.errors.ForeignKeyViolation as error:
            raise UnknownConversation(str(conversation_id)) from error
