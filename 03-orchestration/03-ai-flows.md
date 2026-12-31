# AI in Kestra

Kestra can also call LLMs itself, which is useful for AI jobs that run on a schedule rather than in a chat.
This lesson is optional and **paid**.

## Setup

This project starts a small Kestra image without extra plugins. The AI plugins need the full image, a 3.8 GB
download. Set this in `.env`:

```bash
KESTRA_TAG=v1.3.54
```

Then start Kestra again:

```bash
docker compose --profile orchestration up -d
```

The course has example flows in its
[03-orchestration folder](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/03-orchestration/flows). They
need their own API keys. Check in each flow which provider it uses.

## Code or workflow?

| Use app code, as in module 1, for | Use a workflow for |
|---|---|
| A user who is waiting for an answer | Jobs on a schedule |
| A fast loop with your own logic | Steps that connect several systems |
| Behaviour you want to unit test | Work that needs retries and a run history |

## Several agents

One agent with many tools can lose track. Another option is to split the work. For example:

1. A **researcher** searches and collects facts.
2. A **writer** turns those facts into a report.

Each has a short instruction and only the tools it needs. The price is more LLM calls and more places where
something can go wrong, so try a single agent first.

## Try it

- Design a weekly flow that summarises the questions users asked. Which tasks and which trigger does it need?

---

[← The ingestion flow](02-first-flow.md) · [Module overview](README.md) · [Next steps →](04-next-steps.md)
