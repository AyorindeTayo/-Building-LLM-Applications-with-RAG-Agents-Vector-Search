# Embeddings

## Create some

```python
from ragapp.search import fastembed_embedder

embed = fastembed_embedder("sentence-transformers/all-MiniLM-L6-v2")
vectors = embed(
    [
        "The cat sleeps on the sofa",
        "A kitten is napping on the couch",
        "Invoices are due in 30 days",
    ]
)
print(vectors.shape)
```

This prints `(3, 384)`: three texts with 384 numbers each. A single number has no meaning you can read. Only
the comparison between vectors is useful.

## Compare them

**Cosine similarity** measures whether two vectors point in the same direction. Close to 1 means similar, and
around 0 means unrelated. These vectors have length 1, so it is a simple multiplication:

```python
print((vectors @ vectors.T).round(2))
```

| | Cat | Kitten | Invoices |
|---|---|---|---|
| **Cat** | 1.00 | 0.75 | -0.02 |
| **Kitten** | 0.75 | 1.00 | 0.00 |
| **Invoices** | -0.02 | 0.00 | 1.00 |

The first two sentences share almost no words except "the" and "on", yet they are close. The model has learned
that a kitten is a kind of cat, and that a couch is a sofa.

## Why ONNX?

The usual library, sentence-transformers, installs PyTorch, which is very large. This project uses
[fastembed](https://github.com/qdrant/fastembed), which runs the model with ONNX Runtime instead. That keeps
the Docker image smaller.

## Try it

- Compare "I love this film" with "I hate this film". Are you surprised? Embeddings capture the topic well,
  but opposites can still end up close.
- Try a sentence in another language. This model was trained mainly on English.

---

[← Introduction](01-intro.md) · [Module overview](README.md) · [Vector search →](03-vector-search.md)
