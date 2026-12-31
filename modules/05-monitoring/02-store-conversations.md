# Storing conversations

## Measure every call

All LLM calls go through one class, `LLM` in [`llm.py`](../../src/ragapp/llm.py). It adds up tokens, time and
cost. Because there is a single place, no call is forgotten, even when an agent makes several.

```python
self.usage.cost_usd += (
    tokens_in * self.input_price + tokens_out * self.output_price
) / 1_000_000
```

Providers quote prices per million tokens, usually with a higher price for output. Look up the prices of your
model and set them in `.env`:

```bash
LLM_INPUT_PRICE=<USD per 1M input tokens>
LLM_OUTPUT_PRICE=<USD per 1M output tokens>
```

Then restart the API. Conversations that are already stored keep their old cost.

## One row per conversation

[`monitoring.py`](../../src/ragapp/monitoring.py) stores the question, answer, mode, model, tokens, cost and
time in the table `conversations`. Storing mode and model lets you compare them later.

The values are passed separately from the SQL text, as `%s` placeholders. Never build SQL by joining strings
with user input, because that allows SQL injection.

## Ask your data

Open a SQL prompt in the Docker stack:

```bash
docker compose exec postgres psql -U zoomcamp zoomcamp
```

```sql
SELECT mode, count(*) AS calls, avg(response_seconds) AS seconds, sum(cost_usd) AS cost
FROM conversations
GROUP BY mode
ORDER BY calls DESC;
```

## Privacy

People type personal things into a chat. If others use your app, tell them that questions are stored, limit who
can read the table and delete old rows.

## Try it

- Ask the same question in all three modes and compare the cost with the query above.

---

[← Introduction](01-intro.md) · [Module overview](README.md) · [User feedback →](03-user-feedback.md)
