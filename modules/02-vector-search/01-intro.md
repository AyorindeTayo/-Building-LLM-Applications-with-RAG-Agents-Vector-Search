# Introduction

In module 1, keyword search returned nothing for this question:

> The chatbot invents facts, what can I do?

The answer is in the knowledge base under *Why does the assistant make things up?* A person sees at once that
they mean the same. Keyword search doesn't, because it only compares words.

## Searching by meaning

Vector search turns every text into a list of numbers, called an **embedding**. Texts with a similar meaning
get similar numbers. To search, we:

1. embed all documents once
2. embed the question
3. return the documents whose numbers are closest

```mermaid
flowchart LR
    d[Documents] --> e1[Embedding model] --> i[(Vector index)]
    q[Question] --> e2[Same embedding model] --> i
    i --> r[Closest documents]
```

Both sides must use the same embedding model. Numbers from two different models can't be compared.

## In this module

We create embeddings, search with them, and then do the same inside PostgreSQL. Everything here is free. The
embedding model runs on your own computer and needs no GPU.

---

[Module overview](README.md) · [Embeddings →](02-embeddings.md)
