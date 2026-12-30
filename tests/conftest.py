"""Fakes, so the unit tests need no network, API key or database."""

import re
import zlib
from types import SimpleNamespace

import numpy as np
import pytest

from ragapp.data import fetch_documents
from ragapp.llm import LLM


def fake_embed(texts):
    """Bag-of-words vectors: texts that share words are similar."""
    vectors = np.zeros((len(texts), 512))
    for row, text in enumerate(texts):
        for word in re.findall(r"\w+", text.lower()):
            vectors[row, zlib.crc32(word.encode()) % 512] += 1
    return vectors / np.maximum(np.linalg.norm(vectors, axis=1, keepdims=True), 1e-9)


class FakeResponses:
    def __init__(self, replies):
        self.replies = list(replies)
        self.requests = []

    def create(self, **request):
        self.requests.append({**request, "input": list(request["input"])})
        return self.replies.pop(0)


def text_reply(text):
    message = SimpleNamespace(type="message")
    usage = SimpleNamespace(input_tokens=100, output_tokens=10)
    return SimpleNamespace(output=[message], output_text=text, usage=usage)


def tool_reply(arguments):
    call = SimpleNamespace(type="function_call", call_id="call-1", arguments=arguments)
    usage = SimpleNamespace(input_tokens=100, output_tokens=10)
    return SimpleNamespace(output=[call], output_text="", usage=usage)


def fake_llm(*replies):
    client = SimpleNamespace(responses=FakeResponses(replies))
    return LLM(client=client, model="fake", input_price=1.0, output_price=2.0)


@pytest.fixture
def documents():
    return fetch_documents("data/sample_docs.json")
