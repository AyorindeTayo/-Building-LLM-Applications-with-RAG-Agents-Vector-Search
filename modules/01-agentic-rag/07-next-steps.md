# Next steps

## What we covered

- An LLM needs your documents as context to answer questions about them.
- RAG is search, then a prompt, then the LLM.
- A tool is a description for the model plus a function that your code runs.
- An agent is a loop: ask the model, run its tool calls, repeat until it answers.
- Loops need a limit, and errors should go back to the model.

## RAG or agent?

| | RAG | Agent |
|---|---|---|
| Searches | Always one | The model decides |
| LLM calls | 1 | Usually 2 or more |
| Speed and cost | Lower, predictable | Higher, varies |
| Good for | Simple, direct questions | Vague questions or ones with several parts |

Start with RAG. Use an agent when you can measure that it answers better.
[Module 4](../04-evaluation/README.md) shows how.

## Not covered here

This agent has no memory between questions, uses no framework and doesn't work with other agents. After this
module you can explore:

- the [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/),
  [Pydantic AI](https://ai.pydantic.dev/) or [LangGraph](https://langchain-ai.github.io/langgraph/)
- the [Model Context Protocol](https://modelcontextprotocol.io/) (MCP), a standard way to offer tools to
  different AI apps

You already know the loop inside them, which makes them easier to learn and to debug.

---

[← A second tool](06-second-tool.md) · [Module overview](README.md) · [Module 2: Vector Search →](../02-vector-search/README.md)
