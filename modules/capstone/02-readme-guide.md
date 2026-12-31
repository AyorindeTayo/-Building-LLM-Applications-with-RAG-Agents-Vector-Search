# Writing your README

People who review your project, or might hire you, read the README first. Often they read nothing else.

## A template

```markdown
# <Project name>

<One sentence: what it does and for whom>

![Screenshot of the app](images/app.png)

## Problem
## Dataset           (source, licence, number of entries)
## How it works      (diagram)
## Run it            (exact commands)
## Evaluation        (tables, and what you chose)
## Monitoring        (dashboard screenshot)
## Limits and next steps
```

## Show your decisions

A result alone says little. Explain what you compared and why you chose it:

> We compared three search modes on 30 questions. Hybrid search had the best Hit Rate, because many questions
> contain course codes. We therefore use it in the app.

Use your own numbers, also when they are disappointing. An honest result with an explanation is worth more than
a perfect score nobody believes.

## Test your instructions

Clone your repository into a new folder and follow your README word by word. Better still, ask a friend to do it.

## Before you submit

- [ ] It starts with the commands in the README
- [ ] No API keys in the code, the screenshots or the Git history
- [ ] Every table and screenshot is from your own data
- [ ] The CI pipeline is green
- [ ] Every item in the [criteria](README.md#criteria) is covered or explained

---

[← Introduction](01-intro.md) · [Module overview](README.md)
