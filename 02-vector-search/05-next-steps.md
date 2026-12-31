# Next steps

## What we covered

- An embedding turns the meaning of a text into numbers.
- Cosine similarity tells how close two meanings are.
- Vector search finds answers that use different words.
- pgvector does the same inside PostgreSQL.

## Which storage should I use?

| Option | Good for |
|---|---|
| In memory (minsearch) | Learning, small data that rarely changes |
| PostgreSQL with pgvector | Apps that already use PostgreSQL, or need filters and joins |
| A dedicated vector database | Very large collections or special search features |

## Long documents

Our entries are short. A long article has to be split into **chunks** first, because one vector for ten pages
is too vague, and ten pages don't belong in a prompt. A common start is a few hundred words per chunk with
some overlap.

So far we judged results by looking at them. [Module 4](../04-evaluation/README.md) replaces that with numbers.

---

[← pgvector](04-pgvector.md) · [Module overview](README.md) · [Module 3: Orchestration with Kestra →](../03-orchestration/README.md)
