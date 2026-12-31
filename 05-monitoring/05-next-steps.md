# Next steps

## What we covered

- LLM apps can fail without an error, so watch usage, speed, cost and quality.
- Measure all LLM calls in one place.
- Link feedback to the conversation it belongs to.
- Keep dashboards in Git.

## The improvement loop

```mermaid
flowchart LR
    m[Monitor] --> f[Find bad answers]
    f --> g[Add to ground truth]
    g --> c[Change something]
    c --> e[Evaluate]
    e --> r[Release]
    r --> m
```

This loop connects modules 4 and 5, and it is how an LLM app gets better over time.

## Ideas

- Let the judge from [module 4](../04-evaluation/05-llm-judge.md) grade a sample of the real answers (paid).
- Set up a Grafana alert for high cost.
- Turn on LangSmith with the `LANGSMITH_*` settings in `.env` to see each step of an agent. It sends your
  questions and answers to an outside service.

---

[← The Grafana dashboard](04-grafana.md) · [Module overview](README.md) · [Module 6: Best Practices →](../06-best-practices/README.md)
