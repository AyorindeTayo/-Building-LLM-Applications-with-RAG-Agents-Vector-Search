# Function calling

The RAG pipeline always searches exactly once, using the words of the user. That is a problem when:

- the question is badly worded
- it has two parts that need two searches
- it needs no search at all, such as "hello"

An agent handles these cases because the model itself decides when to search. To do that, it needs a tool.

## Describing a tool

The model can't see your Python code. It only sees this description, from
[`agent.py`](../../src/ragapp/agent.py):

```python
SEARCH_TOOL = {
    "type": "function",
    "name": "search",
    "description": "Search the knowledge base and return the most relevant entries.",
    "parameters": {
        "type": "object",
        "properties": {"query": {"type": "string", "description": "What to look for"}},
        "required": ["query"],
        "additionalProperties": False,
    },
    "strict": True,
}
```

| Part | Meaning |
|---|---|
| `name` | What the model calls the tool |
| `description` | Helps the model decide **when** to use it |
| `parameters` | Which arguments it takes, written as JSON Schema |
| `required` | Arguments it must always give |
| `strict` | Makes the arguments follow the schema |

The description is part of your prompt. A vague one leads to a tool that is used at the wrong time.

## The model doesn't run anything

"Function calling" is a slightly misleading name. The model only *asks* for a call. Your code runs it:

```mermaid
sequenceDiagram
    participant App
    participant LLM
    App->>LLM: question + tool descriptions
    LLM-->>App: call search("pgvector")
    App->>App: run the search
    App->>LLM: search results
    LLM-->>App: final answer
```

This matters for safety. Your code always has the last word on what really happens.

The result goes back with the `call_id` of the request, so the model knows which call it belongs to:

```python
{"type": "function_call_output", "call_id": call.call_id, "output": output}
```

## Try it

- Rewrite the `description` so the model would only search for database questions. What do you expect to
  change?
- Sketch the description of a tool that returns one entry by its `id`.

---

[← The RAG pipeline](03-rag-pipeline.md) · [Module overview](README.md) · [The agent loop →](05-agent-loop.md)
