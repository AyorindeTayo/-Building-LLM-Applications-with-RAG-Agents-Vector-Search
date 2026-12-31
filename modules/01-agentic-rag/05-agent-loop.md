# The agent loop

One tool call is often not enough. The model may see poor results and want to search again. We can't know how
many calls it needs, so we use a loop. That loop is the heart of an agent.

## Three parts

- **Instructions:** its role and rules.
- **Tools:** what it can do. Ours can only search.
- **Message history:** the question, every tool call and every result. Without it, the model would forget what
  it already tried.

## The loop

`run_agent` in [`agent.py`](../../src/ragapp/agent.py) does this:

1. Send the history to the model.
2. Add the reply to the history.
3. If the reply has no tool calls, it is the final answer, so stop.
4. Otherwise run each search, add the results to the history and go back to step 1.

Step 3 in code:

```python
calls = [item for item in response.output if item.type == "function_call"]
if not calls:
    return Answer(response.output_text, list(sources.values()), " | ".join(queries))
```

## It must not run forever

A confused model could keep searching, and every step costs money. So there is a limit of six steps, and the
last step has no tools:

```python
# No tools on the last step, so the model has to answer.
tools = [SEARCH_TOOL] if step < max_steps - 1 else None
```

Without tools, all the model can do is answer with what it has found.

## It must survive mistakes

The model writes the arguments, so they can be wrong. We don't crash. We send the error back as the result,
and the model can correct itself on the next step:

```python
except (json.JSONDecodeError, KeyError) as error:
    output = f"Invalid tool arguments: {error!r}"
```

## Run it (paid)

```python
from ragapp.agent import run_agent
from ragapp.config import get_settings
from ragapp.data import fetch_documents
from ragapp.llm import LLM
from ragapp.search import KeywordSearch

searcher = KeywordSearch(fetch_documents("data/sample_docs.json"))
llm = LLM.from_settings(get_settings())
answer = run_agent("What is hit rate, and how is it different from MRR?", searcher, llm)
print("Searches:", answer.search_query)
print(answer.text)
```

`Searches` shows the queries the model chose. They can differ each time you run it.

## Try it

- Ask *"The chatbot invents facts, what can I do?"* Keyword search finds nothing for these words. Does the
  agent find other words that work?
- Compare the tokens in `llm.usage` with plain RAG for the same question.

---

[← Function calling](04-function-calling.md) · [Module overview](README.md) · [A second tool →](06-second-tool.md)
