# Module 4: Evaluation

[Course page](https://datatalks.club/courses/llm-zoomcamp/04-evaluation)

Ground truth, Hit Rate, MRR and LLM as a judge.

## Lessons

1. [Introduction](01-intro.md): why "it looks good" isn't enough
2. [Ground truth](02-ground-truth.md): questions with a known right answer
3. [Search metrics](03-search-metrics.md): hit Rate and MRR
4. [Comparing search modes](04-compare-search.md): choosing with numbers
5. [LLM as a judge](05-llm-judge.md): grading answers automatically
6. [Next steps](06-next-steps.md): what to remember and where to go

## Code in this repository

- `src/ragapp/evaluation.py`: metrics and judge
- `evals/generate_ground_truth.py`: questions written by the LLM (paid)
- `evals/retrieval.py`: compares the search modes (free, also runs in CI)
- `evals/answers.py`: compares RAG, rewriting and the agent (paid)

## To do

- [ ] Compare search modes with `--mlflow`, then open the MLflow UI
- [ ] Tune `question_boost` and log each value as a run
- [ ] Read ten judge verdicts by hand. Do you agree with them?

## My notes
