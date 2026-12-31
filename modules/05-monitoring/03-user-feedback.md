# User feedback

Users know best whether an answer helped. The [chat UI](../../src/ragapp/ui.py) shows two thumbs below each
answer:

```python
st.feedback("thumbs", key=key, on_change=send_feedback, args=(turn["conversation_id"], key))
```

## Connecting it to the answer

`POST /ask` returns a `conversation_id`. The UI sends it back with the score, `1` or `-1`:

```json
{"conversation_id": "<id from the answer>", "score": 1}
```

The database only accepts feedback for a conversation that exists, and only these two scores:

```sql
conversation_id UUID NOT NULL REFERENCES conversations (id),
score SMALLINT NOT NULL CHECK (score IN (-1, 1))
```

Rules in the database hold no matter which program writes to it.

## Find the bad answers

```sql
SELECT c.created_at, c.mode, c.question, c.answer
FROM conversations c
JOIN feedback f ON f.conversation_id = c.id
WHERE f.score = -1
ORDER BY c.created_at DESC
LIMIT 20;
```

This is the most useful query in the project. Each row is something to fix, and a new question for your
[ground truth](../04-evaluation/02-ground-truth.md).

## Know its limits

Most people never click, and unhappy people click more often than happy ones. Watch how the numbers develop,
and don't read too much into a single value.

## Try it

- Give a thumbs down, then find that conversation with the query.
- What happens if someone changes their mind and clicks the other thumb? Look at the `feedback` table.

---

[← Storing conversations](02-store-conversations.md) · [Module overview](README.md) · [The Grafana dashboard →](04-grafana.md)
