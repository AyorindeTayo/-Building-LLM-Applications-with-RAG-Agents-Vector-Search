# Introduction

You change the prompt, ask two questions, and the answers look better. Did the app improve, or were you lucky
with those two? Without measuring, you can't tell.

## Two things to measure

A bad answer has one of two causes, so we measure both:

| | Question | Metric | Cost |
|---|---|---|---|
| **Retrieval** | Did search find the right document? | Hit Rate, MRR | Free |
| **Answer** | Is the answer correct and useful? | LLM judge | Paid |

Start with retrieval. It is free, fast and gives the same result every time. If the right document isn't
found, a better prompt won't help.

## Offline and online

- **Offline:** test with prepared questions before you release a change. That is this module.
- **Online:** watch real users and their feedback afterwards. That is
  [module 5](../05-monitoring/README.md).

You need both. Prepared questions never cover everything that people will ask.

---

[Module overview](README.md) · [Ground truth →](02-ground-truth.md)
