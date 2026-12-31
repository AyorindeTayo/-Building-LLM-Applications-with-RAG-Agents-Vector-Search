# Next steps

## What we covered

- An orchestrator runs jobs on time, retries them and keeps a history.
- A Kestra flow has tasks and triggers, written in YAML.
- Tasks share results through `outputs`.
- Jobs should be safe to run more than once.

## Good habits

- **Keep secrets out of flows.** Use environment variables or a secret store.
- **Keep logic in your app** and let the flow only call it. Python code is easier to test than YAML.
- **Keep flows in Git**, so you can see what changed.
- **Get told about failures.** A failed job that nobody notices is worse than no job. Kestra can send a
  message when a flow fails.

Next, the [dlt workshop](../workshop-dlt/README.md) shows what happens inside `/ingest`.

---

[← AI in Kestra](03-ai-flows.md) · [Module overview](README.md) · [Workshop: Data Ingestion with dlt →](../workshop-dlt/README.md)
