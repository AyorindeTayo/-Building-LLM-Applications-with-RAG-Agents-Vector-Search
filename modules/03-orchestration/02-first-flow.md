# The ingestion flow

The flow is in
[`ingest_knowledge_base.yaml`](../../kestra/flows/ingest_knowledge_base.yaml). Let's read it in parts.

## The tasks

```yaml
- id: ingest
  type: io.kestra.plugin.core.http.Request
  uri: http://api:8000/ingest
  method: POST
  headers:
    X-Ingest-Token: "{{ envs.ingest_token }}"
```

- `type` chooses the plugin, here an HTTP request.
- `http://api:8000` uses the Docker Compose service name. Inside a container, `localhost` would mean Kestra
  itself.
- `{{ ... }}` is filled in when the flow runs. The token comes from the environment, so the secret isn't in
  the file.

The second task writes the reply to the log:

```yaml
- id: report
  type: io.kestra.plugin.core.log.Log
  message: "{{ outputs.ingest.body }}"
```

`outputs.ingest` is the result of the task with the id `ingest`. This is how tasks pass data on.

## Retry and schedule

```yaml
retry:
  type: constant
  interval: PT1M
  maxAttempts: 3
```

Up to three attempts, one minute apart (`PT1M`).

```yaml
triggers:
  - id: nightly
    type: io.kestra.plugin.core.trigger.Schedule
    cron: "0 2 * * *"
```

The cron fields are minute, hour, day, month and weekday, so this means 02:00 every day.

## Run it

1. Follow [step 7 of the main README](../../README.md#7-schedule-ingestion-with-kestra) to start Kestra and
   import the flow.
2. Execute the flow by hand.
3. Open the log of the `report` task. With the sample data it shows `{"documents":14}`.

## Safe to run twice

Every load replaces the whole table. Running it once or five times gives the same result. This is called
**idempotent**, and it is what makes automatic retries safe.

## Try it

- Change the schedule to every hour.
- Stop the API with `docker compose stop api`, execute the flow and watch the retries. Start it again with
  `docker compose start api`.

---

[← Introduction](01-intro.md) · [Module overview](README.md) · [AI in Kestra →](03-ai-flows.md)
