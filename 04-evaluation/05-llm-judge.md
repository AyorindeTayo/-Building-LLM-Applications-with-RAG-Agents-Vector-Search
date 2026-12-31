# LLM as a judge

There are many ways to word a correct answer, so we can't simply compare text. Reading hundreds of answers
yourself takes too long. Instead, we ask an LLM to grade them.

## The judge

It gets the question, the answer and the reference answer from the knowledge base, and must reply in this form:

```python
class Verdict(BaseModel):
    explanation: str
    relevance: Literal["RELEVANT", "PARTLY_RELEVANT", "NON_RELEVANT"]
```

- **Three clear labels** are easier to use consistently than a score from 1 to 10.
- **The explanation comes first**, so the model reasons before it decides. It also lets you check why.

## Compare three approaches (paid)

```bash
uv run python evals/answers.py --questions 3
```

Each question is answered by plain RAG, by RAG with query rewriting and by the agent. The judge grades each
answer. For three questions that means nine answers and nine grades, and some answers need several LLM calls.

At the end you see the grades per approach and the total tokens. Results can differ slightly between runs.

## Can we trust it?

Not blindly. LLM judges tend to like long answers, and may prefer text from their own model family. Before you
rely on one:

1. Grade 10 to 20 answers yourself.
2. Compare your grades with the judge's.
3. If you often disagree, improve the judge's instructions and repeat.

## Read the result

If the agent and plain RAG score the same, choose plain RAG. It is cheaper and faster. An agent has to earn its
extra cost.

## Try it

- Give `judge` a wrong answer on purpose. Does it notice?

---

[← Comparing search modes](04-compare-search.md) · [Module overview](README.md) · [Next steps →](06-next-steps.md)
