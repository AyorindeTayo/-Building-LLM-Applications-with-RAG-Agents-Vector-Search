# Capstone

[Project page and criteria](https://datatalks.club/courses/llm-zoomcamp/2026/project/project1)

**The course FAQ can't be used as the capstone knowledge base.** Pick your own dataset, and start a
separate GitHub repository from this one.

## Lessons

1. [Introduction](01-intro.md): planning your own project
2. [Writing your README](02-readme-guide.md): showing what you did

## Steps

1. Choose a dataset and describe the problem it solves.
2. Map its fields in `normalise` in `src/ragapp/data.py`, and point `DATA_SOURCE` at it.
3. Write or generate ground truth for it in `data/ground_truth.json`.
4. Compare the search modes and prompts, and keep the best ones.
5. Add screenshots and the evaluation results to the README.

## Criteria

"Ready" means the code exists here. You still have to run it on your data and document the results.

| Criterion | Points | Where | Status |
|---|---|---|---|
| Problem description | 2 | README | To do |
| Retrieval flow | 2 | `src/ragapp/rag.py` | Ready |
| Retrieval evaluation | 2 | `evals/retrieval.py` | Ready, needs your ground truth |
| LLM evaluation | 2 | `evals/answers.py` | Ready, needs a run |
| Interface | 2 | `src/ragapp/ui.py`, `src/ragapp/api.py` | Ready |
| Ingestion pipeline | 2 | `src/ragapp/ingest.py`, `kestra/flows/` | Ready |
| Monitoring | 2 | `monitoring/grafana/` | Ready |
| Containerization | 2 | `docker-compose.yml` | Ready |
| Reproducibility | 2 | README, `uv.lock` | Update for your data |
| Hybrid search | 1 | `src/ragapp/search.py` | Ready, evaluate it |
| Document re-ranking | 1 | `reciprocal_rank_fusion` | Ready |
| Query rewriting | 1 | `rag_rewrite` mode | Ready |
| Bonus: cloud deployment | 2 | `.github/workflows/deploy-aws.yml` | Needs an AWS account |
