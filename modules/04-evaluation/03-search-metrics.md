# Search metrics

For each test question we look at the results and mark the right document. Take three questions with two
results each:

| Question | 1st result | 2nd result |
|---|---|---|
| A | ✅ | |
| B | | ✅ |
| C | | |

## Hit Rate

*How often was the right document found at all?* Here for two of three questions, so 2 / 3 = **0.67**.

## MRR

*How high up was it?* Each question scores 1 divided by the position: first place gives 1, second gives 0.5,
not found gives 0. The mean is (1 + 0.5 + 0) / 3 = **0.5**. MRR stands for mean reciprocal rank.

## In code

Both are one line in [`evaluation.py`](../../src/ragapp/evaluation.py). Check our example:

```python
from ragapp.evaluation import hit_rate, mrr

relevance = [[True, False], [False, True], [False, False]]
print(round(hit_rate(relevance), 2), mrr(relevance))
```

## Which one matters?

We send several documents to the LLM, so the main thing is that the right one is among them. That is Hit Rate.
MRR shows whether you could send fewer documents, which saves tokens. It also matters when people read the
results themselves.

Always compare with the same number of results. More results make a higher Hit Rate easier.

## Try it

- Calculate both by hand for positions 1, 3 and "not found". Then check with the code.

---

[← Ground truth](02-ground-truth.md) · [Module overview](README.md) · [Comparing search modes →](04-compare-search.md)
