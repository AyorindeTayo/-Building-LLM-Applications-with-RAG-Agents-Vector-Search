# Introduction

A normal program breaks with an error. An LLM app can be broken and look fine: it gives a polite answer that is
wrong. You only notice if you watch it.

## What to watch

| Question | Measure |
|---|---|
| Is it used? | Number of conversations |
| Is it fast enough? | Response time |
| What does it cost? | Tokens and cost |
| Are the answers good? | Feedback from users |

## How it fits together

```mermaid
flowchart LR
    ui[Chat UI] -->|question, thumbs up or down| api[API]
    api --> pg[(PostgreSQL)]
    pg --> g[Grafana]
```

The API writes everything to PostgreSQL, and Grafana reads the same tables. There is no extra monitoring
service to maintain.

You need PostgreSQL for this module. The easiest way is the
[full Docker stack](../../README.md#6-run-everything-in-docker). Asking questions is **paid**.

---

[Module overview](README.md) · [Storing conversations →](02-store-conversations.md)
