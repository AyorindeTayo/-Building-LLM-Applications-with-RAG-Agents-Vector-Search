import uuid

import pytest
from fastapi.testclient import TestClient

from conftest import fake_embed, fake_llm, text_reply
from ragapp import api
from ragapp.config import Settings


@pytest.fixture
def settings():
    return Settings(
        _env_file=None,
        openai_api_key="test",
        database_url=None,
        ingest_token=None,
        data_source="data/sample_docs.json",
        search_mode="hybrid",
    )


@pytest.fixture
def client(monkeypatch, settings):
    monkeypatch.setattr(api, "get_settings", lambda: settings)
    monkeypatch.setattr(api, "fastembed_embedder", lambda name: fake_embed)
    monkeypatch.setattr(api.LLM, "from_settings", lambda s: fake_llm(text_reply("hello")))
    with TestClient(api.app) as test_client:
        yield test_client


def test_ask_then_feedback(client):
    reply = client.post("/ask", json={"question": "What is an embedding?"})
    assert reply.status_code == 200
    assert reply.json()["answer"] == "hello"
    assert reply.json()["sources"][0]["id"] == "vec-1"
    body = {"conversation_id": reply.json()["conversation_id"], "score": 1}
    assert client.post("/feedback", json=body).status_code == 204


def test_validation(client):
    assert client.post("/ask", json={"question": ""}).status_code == 422
    bad = {"conversation_id": str(uuid.uuid4()), "score": 5}
    assert client.post("/feedback", json=bad).status_code == 422


def test_ask_without_key_explains_the_problem(client, settings):
    settings.openai_api_key = None
    reply = client.post("/ask", json={"question": "hi"})
    assert reply.status_code == 503
    assert "OPENAI_API_KEY" in reply.text


def test_ingest_is_closed_without_the_right_token(client, settings):
    assert client.post("/ingest").status_code == 403
    settings.ingest_token = "secret"
    assert client.post("/ingest", headers={"X-Ingest-Token": "wrong"}).status_code == 403
