import pytest

from conftest import fake_embed, fake_llm, text_reply, tool_reply
from ragapp.agent import run_agent
from ragapp.rag import answer_question
from ragapp.search import build_searcher


@pytest.fixture
def searcher(documents):
    return build_searcher("keyword", documents, fake_embed)


def test_rag_puts_retrieved_documents_in_the_prompt(searcher):
    llm = fake_llm(text_reply("It adds vectors to PostgreSQL."))
    answer = answer_question("What does pgvector do?", searcher, llm)
    assert answer.text == "It adds vectors to PostgreSQL."
    assert "vec-3" in "".join(llm.client.responses.requests[0]["input"])
    assert llm.usage.cost_usd == pytest.approx((100 * 1.0 + 10 * 2.0) / 1e6)


def test_rewritten_query_is_used_for_search(searcher):
    llm = fake_llm(text_reply("What does pgvector do?"), text_reply("answer"))
    answer = answer_question("pgvectr??", searcher, llm, rewrite=True)
    assert answer.search_query == "What does pgvector do?"
    assert answer.sources[0]["id"] == "vec-3"


def test_agent_searches_then_answers(searcher):
    llm = fake_llm(tool_reply('{"query": "What does pgvector do?"}'), text_reply("done"))
    answer = run_agent("Vectors in Postgres?", searcher, llm)
    assert answer.text == "done"
    assert answer.sources[0]["id"] == "vec-3"
    assert llm.client.responses.requests[1]["input"][-1]["type"] == "function_call_output"


def test_agent_survives_bad_arguments(searcher):
    llm = fake_llm(tool_reply("{not json"), text_reply("done"))
    assert run_agent("hi", searcher, llm).text == "done"
    assert "Invalid tool arguments" in llm.client.responses.requests[1]["input"][-1]["output"]


def test_agent_gets_no_tools_on_the_last_step(searcher):
    llm = fake_llm(tool_reply('{"query": "docker"}'), text_reply("done"))
    run_agent("hi", searcher, llm, max_steps=2)
    assert "tools" in llm.client.responses.requests[0]
    assert "tools" not in llm.client.responses.requests[1]
