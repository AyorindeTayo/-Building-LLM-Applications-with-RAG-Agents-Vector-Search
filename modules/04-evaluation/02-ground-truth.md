# Ground truth

To measure search, we need questions for which we already know the right document. This is called **ground
truth**. Ours is in [`data/ground_truth.json`](../../data/ground_truth.json):

```json
{
  "question": "The chatbot invents facts, what can I do?",
  "document": "rag-2"
}
```

`document` is the id that search should find.

## What makes a good question

The document `rag-2` asks *Why does the assistant make things up?* If the test used those same words, any
search would pass. Real users don't know how your documents are worded, so good test questions use
**different words**.

The best source is real questions from users. When you don't have those yet, let an LLM write some.

## Generate questions (paid)

```bash
uv run python evals/generate_ground_truth.py --documents 3 --output data/generated.json
```

The script sends each document to the LLM and asks for questions that reuse as few of its words as possible.
The reply has to match this structure:

```python
class Questions(BaseModel):
    questions: list[str]
```

This is **structured output**. We get a Python list, not a text that we would have to take apart.

## Check them yourself

Read the generated questions before you trust them. Remove those that:

- are too vague, such as "How does it work?"
- are answered just as well by another document
- no user would ever ask

## Try it

- Write three questions yourself for one document and compare them with the generated ones.

---

[← Introduction](01-intro.md) · [Module overview](README.md) · [Search metrics →](03-search-metrics.md)
