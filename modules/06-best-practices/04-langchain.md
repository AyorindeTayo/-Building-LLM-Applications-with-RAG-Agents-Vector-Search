# LangChain

[LangChain](https://www.langchain.com/) is a popular framework for LLM apps. In
[`langchain_rag.py`](langchain_rag.py) we rebuild our pipeline with it.

## Run it (paid)

```bash
uv run --group learn python modules/06-best-practices/langchain_rag.py "What is MRR?"
```

## How it works

A **retriever** is LangChain's name for something that returns documents. Ours wraps the hybrid search we already
have, so we don't have to rewrite it.

The steps are then joined with `|`. The output of one becomes the input of the next:

```python
return inputs | prompt | llm | StrOutputParser()
```

| LangChain | Our own code |
|---|---|
| `HybridRetriever` | `searcher.search(...)` |
| `ChatPromptTemplate` | `build_prompt(...)` |
| `ChatOpenAI` | `LLM.respond(...)` |
| `StrOutputParser` | `response.output_text` |

## Framework or not?

| | Plain Python | Framework |
|---|---|---|
| Start | You write each step | Many ready-made parts |
| Debugging | You see everything | Some of it is hidden |
| Changing provider | Your own work | Often a small change |
| Updates | Few dependencies | Follow its new versions |

For a small pipeline like this one, plain Python is easy to follow. A framework pays off when you connect many
sources, tools or providers. In both cases, know what happens underneath.

## Try it

- Replace `"hybrid"` with `"vector"` in `langchain_rag.py` and compare the answers.

---

[← Query rewriting](03-query-rewriting.md) · [Module overview](README.md) · [Next steps →](05-next-steps.md)
