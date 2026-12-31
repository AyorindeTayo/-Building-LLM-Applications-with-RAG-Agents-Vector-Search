# Module 1: Agentic RAG

[Course page](https://datatalks.club/courses/llm-zoomcamp/01-agentic-rag)

A RAG pipeline built from keyword search, then an agent that decides when to search.

## Lessons

1. [Introduction](01-intro.md): what we build and why
2. [Search](02-search.md): finding the right documents with keywords
3. [The RAG pipeline](03-rag-pipeline.md): search, prompt and LLM together
4. [Function calling](04-function-calling.md): giving the LLM a tool
5. [The agent loop](05-agent-loop.md): repeating until the answer is ready
6. [A second tool](06-second-tool.md): letting the agent choose between tools
7. [Next steps](07-next-steps.md): what to remember and where to go

## Code in this repository

- `src/ragapp/search.py`: `KeywordSearch` (minsearch)
- `src/ragapp/rag.py`: prompt and fixed pipeline
- `src/ragapp/agent.py`: function calling and the agent loop

## To do

- [ ] Set `DATA_SOURCE=https://datatalks.club/faq/json/llm-zoomcamp.json` in `.env` to use the course FAQ
- [ ] Change the boosts in `KeywordSearch` and watch the results change
- [ ] Ask the same question in `rag` and `agent` mode and compare the sources
- [ ] Add a second tool to the agent

## My notes
