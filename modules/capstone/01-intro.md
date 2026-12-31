# Introduction

In the capstone you build an assistant for a problem of your choice. This repository is your starting point, but
the data, the evaluation and the decisions are yours.

## Choose a dataset

A good dataset:

- is about something you know, so you can judge the answers
- is public, and you are allowed to use it
- contains knowledge the LLM doesn't already have
- has roughly 100 or more entries, so that search matters

Ideas: recipes, product manuals, local government services, university rules, travel guides or the documentation
of a tool you use. The course FAQ isn't allowed.

## Describe the problem first

Write this down before you code. It becomes the start of your README:

1. **Who** has the problem?
2. **What** do they do today, and why is that slow or difficult?
3. **How** does your assistant help?
4. **Three example questions** it must answer.

An example:

> New students search through 80 pages of exam rules to find a deadline. This assistant answers their questions in
> seconds and shows the rule it used.

## Suggested order

1. Load your data and look at it.
2. Write 20 to 30 test questions.
3. Measure the three search modes and choose one.
4. Improve the instructions, then compare RAG with the agent.
5. Run the full stack and collect some feedback.
6. Write the README last, with screenshots and your results.

Get a simple version of the whole app running early. Improving a working app is easier than finishing five
perfect parts.

---

[Module overview](README.md) · [Writing your README →](02-readme-guide.md)
