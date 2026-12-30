# Agentic RAG

[Course page](https://datatalks.club/courses/llm-zoomcamp/01-agentic-rag)

A RAG pipeline built from keyword search, then an agent that decides when to search.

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
