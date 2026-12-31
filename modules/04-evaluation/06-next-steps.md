# Next steps

## What we covered

- Measure search and answers separately.
- Ground truth is a list of questions with the right document.
- Hit Rate tells if it was found, MRR how high up.
- An LLM judge grades answers, but has to be checked by a person.

## A simple routine

1. Measure the current version.
2. Change **one** thing.
3. Measure again with the same questions.
4. Keep the change only if it helps.
5. Add every failure you find in real use to the ground truth.

## It already protects you

The retrieval check runs on every push to GitHub. If the Hit Rate falls below 0.9, the pipeline fails, so a bad
change is noticed early. [Module 7](../07-end-to-end/README.md) explains how.

Next, [module 5](../05-monitoring/README.md) looks at what happens with real users.

---

[← LLM as a judge](05-llm-judge.md) · [Module overview](README.md) · [Module 5: Monitoring →](../05-monitoring/README.md)
