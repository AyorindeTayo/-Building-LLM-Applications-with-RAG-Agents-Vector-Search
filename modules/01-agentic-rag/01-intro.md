# Introduction

In this module we build an assistant that answers questions from a knowledge base. First it follows a fixed
pipeline (RAG). Then we let the model make its own decisions, which turns it into an agent.

The code is plain Python without an agent framework, so you can see every step.

## What an LLM can't do alone

A large language model (LLM) takes text in and produces text out. In this project we call one through an API
and treat it as a black box. It has three limits that matter to us:

- **It doesn't know your data.** It has never seen your documents.
- **Its knowledge has an end date.** It learned from text collected up to some point.
- **It can invent answers.** A wrong answer can sound just as confident as a right one.

## The idea behind RAG

Retrieval-augmented generation (RAG) works like an open-book exam. Before the model answers, we find the
right pages and put them in front of it.

```mermaid
flowchart LR
    q[Question] --> s[Search]
    kb[(Knowledge base)] --> s
    s -->|best matches| p[Prompt]
    q --> p
    p --> llm[LLM]
    llm --> a[Answer]
```

## The knowledge base

The sample data has 14 entries about RAG, search, agents, evaluation and operations. Each one has four
fields:

```json
{
  "id": "vec-1",
  "section": "Vector search",
  "question": "What is an embedding?",
  "answer": "An embedding is a list of numbers that represents the meaning of a text. ..."
}
```

It is small on purpose: you can read all of it in [`data/sample_docs.json`](../../data/sample_docs.json) and
judge for yourself whether an answer is right.

## Before you start

Follow steps 2 and 3 of the [main README](../../README.md) to install the project and add your API key.
Searching is free. Lessons that call the LLM are marked **paid**.

To try the Python examples, start an interactive session from the project folder:

```bash
uv run python
```

---

[Module overview](README.md) · [Search →](02-search.md)
