# Introduction

You now know every part of the project. This module shows how they become one app that someone else can start
and that you can change without fear.

| Part | Module | In the finished app |
|---|---|---|
| RAG and agent | [1](../01-agentic-rag/README.md) | `api` container |
| Vector search | [2](../02-vector-search/README.md) | Inside the API |
| Scheduling | [3](../03-orchestration/README.md) | `kestra` container |
| Ingestion | [dlt](../workshop-dlt/README.md) | `ingest` container, runs once |
| Evaluation | [4](../04-evaluation/README.md) | A check on every push |
| Monitoring | [5](../05-monitoring/README.md) | `postgres` and `grafana` containers |

## Why an API and a UI?

The [UI](../../src/ragapp/ui.py) contains no RAG code. It only calls the [API](../../src/ragapp/api.py). So you
can replace the UI, or add a Slack bot or a mobile app, without touching the logic. The API key also stays on
the server.

## Settings

All settings come from environment variables, read in one file:
[`config.py`](../../src/ragapp/config.py). The same code then runs on your computer, in Docker and in the
cloud, and secrets stay out of Git.

---

[Module overview](README.md) · [Docker →](02-docker.md)
