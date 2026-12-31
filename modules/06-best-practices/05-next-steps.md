# Next steps

## What we covered

- Hybrid search joins keyword and vector results with RRF.
- It can also make results worse, as it does on our sample data.
- Query rewriting helps with messy questions and costs one LLM call.
- A framework gives you ready-made parts, but hides some of the steps.

## When answers are bad

Work through this in order, from cheap to expensive:

1. Is the answer in your data at all?
2. Does search find it? Check with [`retrieval.py`](../../evals/retrieval.py).
3. For long documents: are the chunks a sensible size?
4. Are the instructions clear?
5. Do hybrid search or rewriting improve the numbers?
6. Only then try a larger model or an agent.

Problems are often found in the first three steps, where better technology doesn't help.

In [module 7](../07-end-to-end/README.md) we put everything together.

---

[← LangChain](04-langchain.md) · [Module overview](README.md) · [Module 7: End-to-End Project →](../07-end-to-end/README.md)
