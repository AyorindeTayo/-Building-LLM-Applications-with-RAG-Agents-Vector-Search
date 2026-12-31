# Introduction

A knowledge base gets out of date. Someone has to load the new documents, every day, and notice when it goes
wrong. An **orchestrator** does that for you.

## Why not just a script?

You could start `python -m ragapp.ingest` with cron. It works until something fails at night. An orchestrator
adds:

- **Retries** when a service is briefly unavailable
- **A history** of every run, with logs
- **Order:** step two only starts when step one succeeded
- **A web page** where you can see and start jobs

## Kestra

We use [Kestra](https://kestra.io/). You describe a workflow in a YAML file, called a **flow**.

| Word | Meaning |
|---|---|
| Flow | The whole workflow |
| Task | One step in it |
| Trigger | What starts it, such as a schedule |
| Execution | One run of the flow |

## In this project

```mermaid
flowchart LR
    t[Every night at 02:00] --> k[Kestra]
    k -->|POST /ingest| api[API]
    api -->|dlt| pg[(PostgreSQL)]
    api --> i[New search index]
```

Kestra doesn't load the data itself. It asks the API to do it. That way the loading code exists only once, and
the API can refresh its search index straight after.

---

[Module overview](README.md) · [The ingestion flow →](02-first-flow.md)
