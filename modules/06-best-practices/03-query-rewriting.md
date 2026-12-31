# Query rewriting

People write "pgvectr??" or "it doesnt work". Query rewriting asks the LLM to turn that into a good search
query first.

## The code

The instructions are in [`rag.py`](../../src/ragapp/rag.py):

```python
REWRITE_INSTRUCTIONS = """Rewrite the user's question as one short, self-contained search query.
Fix typos and expand abbreviations. Reply with the query only."""
```

And this is the extra step:

```python
if rewrite:
    query = llm.respond(question, REWRITE_INSTRUCTIONS).output_text.strip() or question
```

Two details are worth copying:

- `or question` falls back to the original if the model returns nothing.
- Only the **search** uses the new query. The answer is still written for the original question, so a poor
  rewrite can't change what the user asked.

## Try it (paid)

Choose **RAG + query rewriting** in the UI, or run:

```python
from ragapp.config import get_settings
from ragapp.data import fetch_documents
from ragapp.llm import LLM
from ragapp.rag import answer_question
from ragapp.search import KeywordSearch

searcher = KeywordSearch(fetch_documents("data/sample_docs.json"))
llm = LLM.from_settings(get_settings())
answer = answer_question("wat does pgvectr do??", searcher, llm, rewrite=True)
print("Searched for:", answer.search_query)
print(answer.text)
```

## When is it worth it?

It adds one LLM call, so every answer takes longer. It helps most with keyword search and messy questions.
Vector search already copes with many differences in wording.

An agent does something similar by itself, because it chooses its own search words.
[`answers.py`](../../evals/answers.py) compares all three.

---

[← Hybrid search and reranking](02-hybrid-search.md) · [Module overview](README.md) · [LangChain →](04-langchain.md)
