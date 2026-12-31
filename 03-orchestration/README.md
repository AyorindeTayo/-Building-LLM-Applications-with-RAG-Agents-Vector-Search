# Module 3: Orchestration with Kestra

[Course page](https://datatalks.club/courses/llm-zoomcamp/03-orchestration)

Scheduled ingestion, plus the RAG and agent flows from the lessons.

## Lessons

1. [Introduction](01-intro.md): why jobs need an orchestrator
2. [The ingestion flow](02-first-flow.md): reading and running our flow
3. [AI in Kestra](03-ai-flows.md): RAG and agents as workflows
4. [Next steps](04-next-steps.md): what to remember and where to go

## Code in this repository

- `kestra/flows/ingest_knowledge_base.yaml`: reloads the knowledge base every night

## To do

- [ ] Start Kestra: `docker compose --profile orchestration up -d`
- [ ] Import `kestra/flows/ingest_knowledge_base.yaml` in the UI and execute it
- [ ] Set `KESTRA_TAG=v1.3.54` in `.env` (3.8 GB download, includes the AI plugins) and start Kestra again
- [ ] Import the course flows from <https://github.com/DataTalksClub/llm-zoomcamp/tree/main/03-orchestration/flows> (they need their own API keys, see lesson 3)
- [ ] Build a multi-agent flow

## My notes
