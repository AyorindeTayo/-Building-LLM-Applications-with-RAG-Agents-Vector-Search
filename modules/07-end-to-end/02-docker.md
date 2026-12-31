# Docker

"It works on my computer" often means that another computer has different versions. A Docker image contains the
app together with everything it needs.

## Start it

Follow [step 6 of the main README](../../README.md#6-run-everything-in-docker), or in short:

```bash
docker compose up --build -d
docker compose ps
```

## The image

The [`Dockerfile`](../../Dockerfile) has some choices you can reuse:

- **Two stages.** The first installs everything. The second copies only the result, without the build tools.
- **Dependencies before code.** Docker keeps finished steps. If only your code changes, it doesn't install all
  packages again.
- **The embedding model is inside.** Containers start without a download.
- **A normal user, not root.** That limits the damage if the app is ever attacked.

## The services

The order matters: the API needs the documents, and the documents need the database.
[`docker-compose.yml`](../../docker-compose.yml) describes that:

```mermaid
flowchart LR
    pg[postgres is healthy] --> i[ingest has finished] --> a[api is healthy] --> u[ui]
    pg --> g[grafana]
```

"Healthy" is more than "started". A **health check** asks each service whether it is really ready.

Two more details:

- The ports start with `127.0.0.1`, so other computers in your network can't reach them.
- Data is kept in **volumes**. It survives `docker compose down`, but not `docker compose down -v`.

## Try it

- Run `docker compose logs ingest`. How many documents were loaded?
- Change a text in `ui.py`, build again and see which steps say `CACHED`.

---

[← Introduction](01-intro.md) · [Module overview](README.md) · [CI/CD →](03-ci-cd.md)
