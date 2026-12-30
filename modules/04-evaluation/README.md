# Evaluation

[Course page](https://datatalks.club/courses/llm-zoomcamp/04-evaluation)

Ground truth, Hit Rate, MRR and LLM as a judge.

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
