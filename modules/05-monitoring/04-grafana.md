# The Grafana dashboard

SQL answers single questions. A dashboard shows the state of the app without asking.

## Open it

1. Start the [Docker stack](../../README.md#6-run-everything-in-docker).
2. Open <http://localhost:3000> and log in as `admin` with your `GRAFANA_PASSWORD`.
3. Choose the dashboard **RAG monitoring**.

It is empty until you ask some questions.

| Panel | What to look for |
|---|---|
| Conversations | A sudden drop can mean the app is down |
| Total cost | Unexpected jumps |
| Positive feedback | A slow decline |
| Slowest 5% take at least | How long your unluckiest users wait |
| Conversations over time | Busy hours |
| Average response time | Changes after a release |
| Tokens | Prompts that keep growing |
| Latest conversations | What people really ask |

## Why the slowest 5%?

An average hides problems. If 90 answers take 1 second and 10 take 30, the average is about 4 seconds, which
sounds fine. But one user in ten waits half a minute. The slowest 5% make that visible.

## Dashboards as code

You didn't have to click anything together, because Grafana loads its setup from files:

- [`postgres.yaml`](../../monitoring/grafana/provisioning/datasources/postgres.yaml): how to reach the database
- [`dashboards.yaml`](../../monitoring/grafana/provisioning/dashboards/dashboards.yaml): where the dashboards are
- [`rag.json`](../../monitoring/grafana/dashboards/rag.json): the dashboard itself

They are in Git, so everyone who starts the project gets the same dashboard. If you change it in the browser,
export the JSON and save it over `rag.json`, or the change stays only on your computer.

## Try it

- Add a panel that shows the cost per mode.

---

[← User feedback](03-user-feedback.md) · [Module overview](README.md) · [Next steps →](05-next-steps.md)
