# A second tool

With one tool, the agent only decides *when* to search. With two, it also decides *which* tool fits. Here we
add one that lists the topics in the knowledge base, for questions such as "What can you help me with?"

Build this in your own script or notebook first, so the app keeps working.

## The functions

```python
import json

from ragapp.data import fetch_documents
from ragapp.search import KeywordSearch

documents = fetch_documents("data/sample_docs.json")
searcher = KeywordSearch(documents)


def search(query: str) -> list[dict]:
    return searcher.search(query, limit=5)


def list_sections() -> list[str]:
    return sorted({doc["section"] for doc in documents})


FUNCTIONS = {"search": search, "list_sections": list_sections}
print(list_sections())
```

`FUNCTIONS` connects the name the model uses to the function we run. Only functions in this dictionary can
ever be called.

## The descriptions

```python
from ragapp.agent import SEARCH_TOOL

SECTIONS_TOOL = {
    "type": "function",
    "name": "list_sections",
    "description": "List the topics in the knowledge base. Use it when asked what you can help with.",
    "parameters": {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False,
    },
    "strict": True,
}
```

## Running any tool

```python
def run_tool(call) -> dict:
    try:
        output = json.dumps(FUNCTIONS[call.name](**json.loads(call.arguments)))
    except (json.JSONDecodeError, KeyError, TypeError) as error:
        output = f"Tool call failed: {error!r}"
    return {"type": "function_call_output", "call_id": call.call_id, "output": output}
```

## The loop

It is the same loop as before. Only the tools and the way we run them changed:

```python
def two_tool_agent(question: str, llm, max_steps: int = 6) -> str:
    instructions = "Answer only from what your tools return. If that isn't enough, say so."
    messages = [{"role": "user", "content": question}]
    for step in range(max_steps):
        tools = [SEARCH_TOOL, SECTIONS_TOOL] if step < max_steps - 1 else None
        response = llm.respond(messages, instructions, tools=tools)
        messages.extend(response.output)
        calls = [item for item in response.output if item.type == "function_call"]
        if not calls:
            return response.output_text
        for call in calls:
            print("tool:", call.name, call.arguments)
            messages.append(run_tool(call))
    raise RuntimeError("The agent did not finish")
```

## Run it (paid)

```python
from ragapp.config import get_settings
from ragapp.llm import LLM

llm = LLM.from_settings(get_settings())
print(two_tool_agent("What topics can you help me with?", llm))
print(two_tool_agent("Where should I store API keys?", llm))
```

Watch the `tool:` lines to see which tool it picks.

## Try it

- Add a third tool, `get_entry(entry_id)`, which returns one document. What should it return for an unknown id?
- When it works, add your new tool to `src/ragapp/agent.py` and write a test like the ones in
  `tests/test_rag.py`. They use a fake LLM, so they are free.

---

[← The agent loop](05-agent-loop.md) · [Module overview](README.md) · [Next steps →](07-next-steps.md)
