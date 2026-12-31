# LLM Zoomcamp lab

A question-answering assistant that replies from your own documents, using retrieval-augmented generation
(RAG). It covers the whole path from loading data to a monitored, tested and containerised app, and it is
built to be used while following [LLM Zoomcamp](https://datatalks.club/courses/llm-zoomcamp/).

**The problem it solves:** a language model on its own doesn't know your documents and may invent an answer.
This app first searches a knowledge base, gives the best matches to the model as context, and shows the
sources next to each answer. If the knowledge base has no answer, the model is told to say so.

The included sample data is 14 short questions and answers about RAG, search, agents and evaluation.
You can replace it with [your own data](#5-load-your-own-data).

## Contents

1. [How it works](#1-how-it-works)
2. [Get the code](#2-get-the-code)
3. [Configure and install](#3-configure-and-install)
4. [Run the app](#4-run-the-app)
5. [Load your own data](#5-load-your-own-data)
6. [Run everything in Docker](#6-run-everything-in-docker)
7. [Schedule ingestion with Kestra](#7-schedule-ingestion-with-kestra)
8. [Evaluate](#8-evaluate)
9. [Monitor](#9-monitor)
10. [Test and check the code](#10-test-and-check-the-code)
11. [CI/CD and deployment](#11-cicd-and-deployment)
12. [Course modules and capstone](#12-course-modules-and-capstone)
13. [Troubleshooting](#13-troubleshooting)

## 1. How it works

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

1. **Ingest:** a dlt pipeline loads the documents into PostgreSQL.
2. **Index:** when the API starts, it reads the documents and builds the search index in memory.
3. **Answer:** the API searches for the question, sends the five best matches to the LLM and returns the
   answer with its sources.
4. **Record:** each conversation, its cost and any feedback are stored in PostgreSQL.
5. **Monitor:** Grafana shows those tables as a dashboard.

| Part | Tool |
|---|---|
| Keyword and vector search | minsearch, with fastembed (ONNX) embeddings |
| LLM | OpenAI, or a provider with an OpenAI-compatible Responses API |
| API and chat UI | FastAPI, Streamlit |
| Ingestion and scheduling | dlt, Kestra |
| Storage and monitoring | PostgreSQL, Grafana |
| Evaluation | Hit Rate, MRR, LLM judge, MLflow |
| Packaging and CI/CD | uv, Docker Compose, GitHub Actions |

```text
src/ragapp/     the app: search, RAG, agent, API, UI, ingestion, monitoring
data/           sample documents and evaluation questions
evals/          retrieval and answer evaluation
pipelines/      copies conversations to DuckDB for analysis
kestra/         scheduled ingestion flow
monitoring/     Grafana data source and dashboard
01-… to 07-…    course modules: lessons and exercises, one folder per module
workshop-dlt/   dlt workshop lessons
capstone/       guide for your own project
tests/          unit tests and PostgreSQL tests
.github/        CI/CD workflows
```

## 2. Get the code

You need:

- Linux, or Windows with Ubuntu in WSL
- [uv](https://docs.astral.sh/uv/)
- Docker with Compose, for PostgreSQL, Grafana and Kestra
- an API key from OpenAI or a compatible provider; using the LLM usually costs money

In an Ubuntu (WSL) terminal, clone the repository into your Linux home folder:

```bash
mkdir -p ~/projects
git clone https://github.com/AyorindeTayo/-Building-LLM-Applications-with-RAG-Agents-Vector-Search.git ~/projects/llm-zoomcamp-lab
cd ~/projects/llm-zoomcamp-lab
```

Keep the project in your Linux home folder, not under `/mnt/c`. File access is much faster there, and the
Windows path length limit doesn't apply. In Windows File Explorer you can find it under
`\\wsl.localhost\Ubuntu-24.04\home\<your WSL username>\projects\llm-zoomcamp-lab`.

To get newer changes later, run `git pull` in that folder.

## 3. Configure and install

Run this and all later commands from the project folder:

```bash
cp .env.example .env
uv sync
```

Open `.env` in an editor (for example `code .env`) and fill in the settings you need. Git ignores this file.
Never commit it.

| Setting | Needed for | Meaning |
|---|---|---|
| `OPENAI_API_KEY` | Answers | Your LLM provider's key |
| `LLM_MODEL` | Optional | Model name, `gpt-5.4-mini` by default |
| `LLM_BASE_URL` | Other providers | Address of an OpenAI-compatible API |
| `LLM_INPUT_PRICE`, `LLM_OUTPUT_PRICE` | Cost tracking | USD per 1M tokens; `0` means cost isn't tracked |
| `DATA_SOURCE` | Your own data | A JSON file or an http(s) URL |
| `SEARCH_MODE` | Optional | `vector` (default), `keyword` or `hybrid` |
| `POSTGRES_PASSWORD`, `GRAFANA_PASSWORD` | Docker | Passwords you choose; letters and digits only |
| `INGEST_TOKEN` | `POST /ingest`, Kestra | A secret you choose; the endpoint refuses requests while it is empty |
| `KESTRA_USER`, `KESTRA_PASSWORD` | Kestra | Login; the password needs 8 characters, an upper-case letter and a digit |
| `DATABASE_URL` | PostgreSQL without the full Docker stack | See [below](#store-conversations-while-running-locally) |
| `LANGSMITH_*` | Optional | Sends LLM traces to LangSmith |

## 4. Run the app

Start the API. The first start downloads the embedding model.

```bash
uv run uvicorn ragapp.api:app --reload
```

In a second terminal, start the chat UI and open <http://localhost:8501> in your browser:

```bash
uv run streamlit run src/ragapp/ui.py --server.headless true
```

Try a question such as *"Why does the assistant make things up?"* and choose a mode in the sidebar:

| Mode in the UI | `mode` in the API | What happens |
|---|---|---|
| RAG | `rag` | Search once, then answer |
| RAG + query rewriting | `rag_rewrite` | The LLM first turns the question into a better search query |
| Agent | `agent` | The LLM decides what to search for, and can search several times |

Query rewriting and the agent make extra LLM calls, so they are usually slower and cost more.

### Use the API directly

Interactive documentation is at <http://localhost:8000/docs>.

```bash
curl http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is an embedding?", "mode": "rag"}'
```

| Endpoint | Does |
|---|---|
| `GET /health` | Shows that the API is running |
| `POST /ask` | Returns `answer`, `sources` and `conversation_id` |
| `POST /feedback` | Stores a `score` of `1` or `-1` for a `conversation_id` |
| `POST /ingest` | Reloads the documents; needs the `X-Ingest-Token` header |

### Store conversations while running locally

Without `DATABASE_URL`, the app reads documents straight from `DATA_SOURCE` and doesn't store conversations
or feedback. To store them, set `POSTGRES_PASSWORD` in `.env`, uncomment `DATABASE_URL` and put the same
password in it. Then start only the database, load the documents and restart the API:

```bash
docker compose up -d --wait postgres
uv run python -m ragapp.ingest
```

## 5. Load your own data

1. Prepare a JSON list. `question` and `answer` are required. `section` is optional, and an `id` is created
   when it is missing.

   ```json
   [
     {
       "id": "returns-1",
       "section": "Returns",
       "question": "How long do I have to return an item?",
       "answer": "You can return it within 30 days."
     }
   ]
   ```

   If your fields have other names, map them in `normalise` in
   [`src/ragapp/data.py`](src/ragapp/data.py).

2. Save it in `data/` and set `DATA_SOURCE` in `.env` to its path, for example `data/my_docs.json`, or to an
   http(s) URL. The course FAQ is at `https://datatalks.club/faq/json/llm-zoomcamp.json`.

3. Load it, depending on how you run the app:

   | Setup | What to do |
   |---|---|
   | Local, without `DATABASE_URL` | Restart the API |
   | Local, with `DATABASE_URL` | Run `uv run python -m ragapp.ingest`, then restart the API |
   | Docker | Run `docker compose up --build -d` |

Each load replaces all the documents, so entries deleted from the source disappear too. Once PostgreSQL
holds documents, the API uses those, so changing `DATA_SOURCE` has no effect until you load again.

## 6. Run everything in Docker

Stop the API and UI from step 4 first (Ctrl+C), because Docker uses the same ports. Set `POSTGRES_PASSWORD`,
`GRAFANA_PASSWORD` and `OPENAI_API_KEY` in `.env`, then:

```bash
docker compose up --build -d      # build and start
docker compose ps                 # check the state
docker compose logs -f api        # watch the API
```

This starts PostgreSQL, loads the documents, and then starts the API, the UI and Grafana.

| Service | Address | Login |
|---|---|---|
| Chat UI | <http://localhost:8501> | |
| API docs | <http://localhost:8000/docs> | |
| Grafana | <http://localhost:3000> | `admin` / `GRAFANA_PASSWORD` |
| Kestra ([step 7](#7-schedule-ingestion-with-kestra)) | <http://localhost:8080> | `KESTRA_USER` / `KESTRA_PASSWORD` |

The ports are only open on your own computer. To stop everything, including Kestra, and keep your data:

```bash
docker compose --profile orchestration down
```

## 7. Schedule ingestion with Kestra

Kestra reloads the knowledge base every night at 02:00 by calling `POST /ingest`.

1. Set `INGEST_TOKEN`, `KESTRA_USER` and `KESTRA_PASSWORD` in `.env`.
2. Start the stack with Kestra:

   ```bash
   docker compose --profile orchestration up --build -d
   ```

3. Open <http://localhost:8080> and log in.
4. Import [`kestra/flows/ingest_knowledge_base.yaml`](kestra/flows/ingest_knowledge_base.yaml) as a flow.
5. Execute it once by hand. The log of the `report` task shows how many documents were loaded.

The computer and the containers must be running at 02:00 for the scheduled run to start then.

**Why Kestra and not Airflow?** Both schedule and monitor workflows, so running both would add work without
adding a feature. The course teaches Kestra, and this project has one small scheduled job. Airflow also
doesn't run natively on Windows. To switch, replace the flow with a DAG that calls `POST /ingest`. GitHub
Actions doesn't replace either one: it tests and ships code, while Kestra runs the data jobs.

## 8. Evaluate

### Search quality (free)

```bash
uv run python evals/retrieval.py
```

This checks whether each question in `data/ground_truth.json` finds its expected document:

- **Hit Rate:** the share of questions whose document is in the top results.
- **MRR:** how close to the top it is; 1.0 means always first.

Results on the 14 sample documents and questions (top 3 results):

| Mode | Hit Rate | MRR |
|---|---|---|
| keyword | 0.571 | 0.488 |
| **vector** (default) | 1.000 | 0.917 |
| hybrid | 1.000 | 0.798 |

This sample is tiny and only shows that the tooling works. Measure again on your own data before you
choose a mode.

To log the runs and compare them in MLflow:

```bash
uv run --group eval python evals/retrieval.py --mlflow
uv run --group eval mlflow ui --backend-store-uri sqlite:///mlflow.db
```

### Answer quality (paid)

```bash
uv run python evals/answers.py --questions 3
```

This answers each question in all three modes, and an LLM judge grades every answer as `RELEVANT`,
`PARTLY_RELEVANT` or `NON_RELEVANT`. It also prints the tokens and cost used. No results are published here
yet.

### Questions for your own data (paid)

The ground truth must belong to the documents in `DATA_SOURCE`. Let the LLM write a first version:

```bash
uv run python evals/generate_ground_truth.py --documents 3 --output data/generated.json
uv run python evals/retrieval.py --ground-truth data/generated.json
```

Read the questions and correct them, then save them as `data/ground_truth.json`, which `answers.py` and CI
use. CI evaluates `data/sample_docs.json` unless you set `DATA_SOURCE` in the workflow or change the default
in `src/ragapp/config.py`.

## 9. Monitor

Open Grafana at <http://localhost:3000> and choose the **RAG monitoring** dashboard. It refreshes every
30 seconds and shows the last 24 hours:

- number of conversations, total cost and share of positive feedback
- response time, including the slowest 5%
- conversations and tokens over time
- the latest conversations

Ask a few questions in the chat UI and click thumbs up or down to fill it. Cost stays at 0 until you set
`LLM_INPUT_PRICE` and `LLM_OUTPUT_PRICE`.

To analyse the conversations separately, set `DATABASE_URL` and copy them to DuckDB. Later runs only add new
rows:

```bash
uv run python pipelines/traces.py
```

## 10. Test and check the code

```bash
uv run pytest                   # tests; no API key needed
uv run ruff check --fix .       # find problems and fix the simple ones
uv run ruff format .            # format the code
```

The PostgreSQL tests are skipped unless `TEST_DATABASE_URL` is set. They replace the stored documents and add
test conversations, so use a separate database. CI runs them for you.

## 11. CI/CD and deployment

| Workflow | Runs | Does |
|---|---|---|
| `ci-cd.yml` | Every pull request and push to `main` | Lint, tests with PostgreSQL, retrieval quality check, starts the Docker stack. On `main` it then publishes the image to GitHub Container Registry |
| `llm-eval.yml` | By hand | Grades answers with an LLM judge. Needs the `OPENAI_API_KEY` repository secret |
| `deploy-aws.yml` | By hand, on `main` | Deploys to an existing AWS ECS service |

CI fails when the Hit Rate of the chosen search mode drops below 0.9.

### Deploy to AWS (optional)

The workflow builds the image, pushes it to Amazon ECR and updates one container of an ECS service. It
doesn't create any AWS resources. You need an ECR repository, a running ECS service, a database and an IAM
role that GitHub can assume through OIDC.

1. In the GitHub repository settings, add these Actions variables: `AWS_REGION`, `AWS_ROLE_ARN`,
   `ECR_REPOSITORY`, `ECS_CLUSTER`, `ECS_SERVICE` and `ECS_CONTAINER`.
2. Set the app's own settings, such as `OPENAI_API_KEY` and `DATABASE_URL`, in the ECS task definition.
3. Start **Deploy to AWS ECS** from the Actions tab.

The API has no login. Restrict who can reach it before you put it on the internet, because every question
uses your LLM key.

## 12. Course modules and capstone

Each folder has short lessons that explain the code in this repository, and exercises to try. Start with the
[introduction to module 1](01-agentic-rag/01-intro.md) and follow the links at the bottom of each page.

| Folder | Topic |
|---|---|
| [01-agentic-rag](01-agentic-rag/README.md) | Search, prompting, function calling |
| [02-vector-search](02-vector-search/README.md) | Embeddings, pgvector |
| [03-orchestration](03-orchestration/README.md) | Kestra |
| [workshop-dlt](workshop-dlt/README.md) | dlt pipelines and LLM traces |
| [04-evaluation](04-evaluation/README.md) | Hit Rate, MRR, LLM judge, MLflow |
| [05-monitoring](05-monitoring/README.md) | PostgreSQL, feedback, Grafana |
| [06-best-practices](06-best-practices/README.md) | Hybrid search, reranking, LangChain |
| [07-end-to-end](07-end-to-end/README.md) | The full stack |
| [capstone](capstone/README.md) | Your own project, with the scoring criteria |

The lessons are written for this project and follow the module order of the free
[LLM Zoomcamp course](https://github.com/DataTalksClub/llm-zoomcamp) by DataTalks.Club, which has videos and
homework too.

Two demos use the extra `learn` packages:

```bash
# search inside PostgreSQL; needs DATABASE_URL
uv run --group learn python 02-vector-search/pgvector_demo.py "store vectors in postgres"
# the same RAG flow in LangChain; paid
uv run --group learn python 06-best-practices/langchain_rag.py "What is MRR?"
```

For the capstone, use your own dataset in a separate repository. The course FAQ isn't allowed. Describe your
problem in the README, and add screenshots and your own evaluation results.

## 13. Troubleshooting

| Problem | Solution |
|---|---|
| `OPENAI_API_KEY is not set` | Fill it in in `.env`, then restart the API, or run `docker compose up -d` |
| `The LLM provider returned an error` | Read the API log. Check the key, your credit, `LLM_MODEL` and `LLM_BASE_URL` |
| `Could not reach the API` in the UI | Start the API first and check <http://localhost:8000/health> |
| `set it in .env` from Docker Compose | Fill in `POSTGRES_PASSWORD` and `GRAFANA_PASSWORD` |
| A port is already in use | Stop the local API and UI, or the other program that uses the port |
| PostgreSQL rejects the password after you changed it | The password is only set when the database is first created. Put the old one back, or run `docker compose --profile orchestration down -v`, which **deletes all stored data**, Kestra's included |
| New documents don't appear | Load them again, see [step 5](#5-load-your-own-data) |
| `Invalid ingest token` | Set `INGEST_TOKEN`, then recreate the containers with `docker compose --profile orchestration up -d` |
| The Grafana dashboard is empty | Ask a question through the Docker stack and check the time range |
| Evaluation scores are close to 0 | `data/ground_truth.json` doesn't belong to the documents in `DATA_SOURCE` |
