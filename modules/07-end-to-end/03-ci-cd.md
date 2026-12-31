# CI/CD

Continuous integration (CI) tests each change as soon as you push it. Continuous delivery (CD) prepares it for
release. GitHub Actions does both for us, as described in
[`ci-cd.yml`](../../.github/workflows/ci-cd.yml).

```mermaid
flowchart LR
    p[Push] --> l[lint] & t[test] & r[retrieval-eval] & d[docker]
    l & t & r & d --> b[publish, only on main]
```

| Job | Checks |
|---|---|
| `lint` | Style and simple mistakes, with Ruff |
| `test` | Unit tests, and tests with a real PostgreSQL |
| `retrieval-eval` | The Hit Rate is at least 0.9 |
| `docker` | The whole stack starts |
| `publish` | Saves the image in GitHub Container Registry |

`retrieval-eval` is what makes this pipeline special for AI. Code can pass all tests and still find worse
documents.

## Testing without an LLM

Real LLM calls cost money and give a different answer each time. So the tests use a fake LLM with fixed replies,
from [`conftest.py`](../../tests/conftest.py):

```python
llm = fake_llm(tool_reply('{"query": "What does pgvector do?"}'), text_reply("done"))
```

This tests **our** code: does the agent run the search, and does it stop? How good the answers are is the job of
the LLM evaluation, which you start by hand.

## Break it on purpose

Keyword search scores 0.571 on our test questions, so the check should refuse it. Try it on your computer:

```bash
SEARCH_MODE=keyword uv run python evals/retrieval.py --min-hit-rate 0.9
```

The last line says `keyword hit rate 0.571 is below 0.9`, and the command fails. On GitHub that would stop
`publish`.

To see it there, create a branch, change the default `search_mode` in `config.py` to `"keyword"` and open a pull
request. Close it afterwards without merging.

## Try it

- Before each push, run the free checks yourself:

  ```bash
  uv run ruff check . && uv run ruff format --check . && uv run pytest
  ```

---

[← Docker](02-docker.md) · [Module overview](README.md) · [Next steps →](04-next-steps.md)
