# LLM Zoomcamp lab

A working RAG project to use while following [LLM Zoomcamp](https://datatalks.club/courses/llm-zoomcamp/).
Every module has a folder in `modules/` that says what to do and which code in `src/ragapp` belongs to it.

```mermaid
flowchart LR
    source[Dataset] -->|dlt| pg[(PostgreSQL)]
    kestra[Kestra, nightly] -->|POST /ingest| api
    pg --> api[FastAPI: RAG and agent]
    ui[Streamlit] --> api
    api --> llm[LLM API]
    api -->|conversations, feedback| pg
    pg --> grafana[Grafana]
```

## Get the code

In an Ubuntu (WSL) terminal, clone the repository into your Linux home folder:

```bash
mkdir -p ~/projects
git clone https://github.com/AyorindeTayo/-Building-LLM-Applications-with-RAG-Agents-Vector-Search.git ~/projects/llm-zoomcamp-lab
cd ~/projects/llm-zoomcamp-lab
```

To get newer changes later, run `git pull` in that folder. In Windows File Explorer you can find it under
`\\wsl.localhost\Ubuntu-24.04\home\<your WSL username>\projects\llm-zoomcamp-lab`.

## Quick start (WSL)

All commands run in an Ubuntu (WSL) terminal. You need [uv](https://docs.astral.sh/uv/), and Docker for
the full stack. You also need an API key from OpenAI or another provider with an OpenAI-compatible
Responses API.

Keep the project in your Linux home folder (`~/projects/...`), not under `/mnt/c`. File access is much
faster there, and the Windows path length limit doesn't apply.

```bash
cd ~/projects/llm-zoomcamp-lab
cp .env.example .env
code .env          # fill in OPENAI_API_KEY
uv sync
uv run pytest
uv run uvicorn ragapp.api:app --reload
```

In a second WSL terminal, start the chat UI and open <http://localhost:8501> in your Windows browser:

```bash
cd ~/projects/llm-zoomcamp-lab
uv run streamlit run src/ragapp/ui.py --server.headless true
```

## Everything in Docker

Stop the two commands above first (Ctrl+C), because Docker uses the same ports. Fill in the Docker Compose
section of `.env`, then:

```bash
docker compose up --build -d      # start
docker compose logs -f api        # watch the API
docker compose --profile orchestration up -d            # also start Kestra
docker compose --profile orchestration down             # stop everything; your data is kept
```

| Service | Address | Login |
|---|---|---|
| Chat UI | <http://localhost:8501> | |
| API docs | <http://localhost:8000/docs> | |
| Grafana | <http://localhost:3000> | `admin` / `GRAFANA_PASSWORD` |
| Kestra (`--profile orchestration`) | <http://localhost:8080> | `KESTRA_USER` / `KESTRA_PASSWORD` |

## Modules

| Folder | Topic |
|---|---|
| [01-agentic-rag](modules/01-agentic-rag/README.md) | Search, prompting, function calling |
| [02-vector-search](modules/02-vector-search/README.md) | Embeddings, pgvector |
| [03-orchestration](modules/03-orchestration/README.md) | Kestra |
| [workshop-dlt](modules/workshop-dlt/README.md) | dlt pipelines and LLM traces |
| [04-evaluation](modules/04-evaluation/README.md) | Hit Rate, MRR, LLM judge, MLflow |
| [05-monitoring](modules/05-monitoring/README.md) | PostgreSQL, feedback, Grafana |
| [06-best-practices](modules/06-best-practices/README.md) | Hybrid search, reranking, LangChain |
| [07-end-to-end](modules/07-end-to-end/README.md) | The full stack |
| [capstone](modules/capstone/README.md) | Your own project, with the scoring criteria |

## Evaluation

```bash
uv run python evals/retrieval.py                        # free
uv run --group eval python evals/retrieval.py --mlflow  # also logs to MLflow
uv run --group eval mlflow ui --backend-store-uri sqlite:///mlflow.db
uv run python evals/answers.py --questions 3            # paid: calls the LLM
```

Results on the 14 sample documents and questions (top 3 results):

| Mode | Hit Rate | MRR |
|---|---|---|
| keyword | 0.571 | 0.488 |
| **vector** (default) | 1.000 | 0.917 |
| hybrid | 1.000 | 0.798 |

This sample is tiny and only shows that the tooling works. Measure again on your own data before you
choose a mode.

## CI/CD with GitHub Actions

| Workflow | Runs | Does |
|---|---|---|
| `ci-cd.yml` | Every pull request and push to `main` | Lint, tests with PostgreSQL, retrieval quality check, starts the Docker stack. On `main` it then publishes the image to GitHub Container Registry |
| `llm-eval.yml` | By hand | Grades answers with an LLM judge. Needs the `OPENAI_API_KEY` secret |
| `deploy-aws.yml` | By hand | Deploys to an existing AWS ECS service. The variables it needs are listed in the file |

## Why Kestra and not Airflow?

Both schedule and monitor workflows, so running both would add work without adding a feature. The course
teaches Kestra, and this project has one small scheduled job. Airflow also doesn't run natively on Windows.
The capstone accepts Airflow too. To switch, replace the
Kestra flow with a DAG that calls `POST /ingest`.

GitHub Actions doesn't replace either one. It tests and ships code, while Kestra runs the data jobs.
